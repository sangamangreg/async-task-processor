# Terraform configuration for AWS resources
# Required for async task processing system

# AWS provider configuration
provider "aws" {
  region = "eu-west-1"
}

# SQS Queue
# Used for asynchronous task submission
resource "aws_sqs_queue" "tasks_queue" {
  name = "tasks-queue"
}

# DynamoDB Table
# Stores task state and results
resource "aws_dynamodb_table" "tasks_table" {
  name         = "tasks"
  billing_mode = "PAY_PER_REQUEST" # Avoids capacity planning
  hash_key     = "task_id"

  attribute {
    name = "task_id"
    type = "S"
  }
}

# Outputs
# Used to wire infrastructure into the app
output "sqs_queue_url" {
  value = aws_sqs_queue.tasks_queue.id
}

output "dynamodb_table_name" {
  value = aws_dynamodb_table.tasks_table.name
}
