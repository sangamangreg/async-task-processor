"""
Exposes REST endpoints for:
- Submitting tasks asynchronously
- Fetching task status & result

The API is intentionally thin and non-blocking.
"""

from fastapi import FastAPI, HTTPException
import uuid
import json

from models import TaskRequest, TaskResponse
from aws import sqs, dynamodb, QUEUE_URL, TABLE_NAME

# Create FastAPI application
app = FastAPI(title="Async Task Processor")


@app.post("/tasks", response_model=TaskResponse)
def submit_task(request: TaskRequest):
    """
    Accepts a task submission request.

    Flow:
    1. Generate unique task ID
    2. Push task to SQS
    3. Store initial task state in DynamoDB
    4. Return immediately to caller
    """

    task_id = str(uuid.uuid4())

    try:
        # Send task to SQS for asynchronous processing
        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps({
                "task_id": task_id,
                "type": request.type,
                "payload": request.payload
            })
        )

        # Persist initial task state
        dynamodb.put_item(
            TableName=TABLE_NAME,
            Item={
                "task_id": {"S": task_id},
                "status": {"S": "submitted"}
            }
        )

    except Exception as e:
        # Fail fast if infrastructure interaction fails
        raise HTTPException(status_code=500, detail=str(e))

    return TaskResponse(task_id=task_id, status="submitted")


@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    """
    Fetches current task status and result (if available).
    """

    response = dynamodb.get_item(
        TableName=TABLE_NAME,
        Key={"task_id": {"S": task_id}}
    )

    if "Item" not in response:
        raise HTTPException(status_code=404, detail="Task not found")

    item = response["Item"]

    # Result is optional until task is completed
    result = json.loads(item["result"]["S"]) if "result" in item else None

    return {
        "task_id": task_id,
        "status": item["status"]["S"],
        "result": result
    }
