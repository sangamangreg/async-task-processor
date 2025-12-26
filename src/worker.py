"""
Continuously polls SQS, processes tasks,
and updates DynamoDB with results.

Designed to be simple and resilient for demo purposes.
"""

import json
import time

from aws import sqs, dynamodb, QUEUE_URL, TABLE_NAME
from tasks import handle_task


def process_message(message):
    """
    Processes a single SQS message.
    """

    body = json.loads(message["Body"])
    task_id = body["task_id"]
    task_type = body["type"]
    payload = body["payload"]

    try:
        # Execute business logic
        result = handle_task(task_type, payload)

        # Persist successful result
        dynamodb.update_item(
            TableName=TABLE_NAME,
            Key={"task_id": {"S": task_id}},
            UpdateExpression="SET #s = :s, result = :r",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={
                ":s": {"S": "completed"},
                ":r": {"S": json.dumps(result)}
            }
        )

    except Exception as e:
        # Persist failure state
        dynamodb.update_item(
            TableName=TABLE_NAME,
            Key={"task_id": {"S": task_id}},
            UpdateExpression="SET #s = :s, error = :e",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={
                ":s": {"S": "failed"},
                ":e": {"S": str(e)}
            }
        )


def run():
    """
    Worker main loop.
    Long polling reduces unnecessary SQS calls.
    """

    while True:
        response = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=20
        )

        for message in response.get("Messages", []):
            process_message(message)

            # Remove message only after successful processing
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=message["ReceiptHandle"]
            )

        time.sleep(1)


if __name__ == "__main__":
    run()
