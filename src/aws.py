"""
Centralised AWS client creation.
This avoids scattering boto3 setup across the codebase
and makes future mocking / replacement easier.
"""

import boto3
import os

# AWS region (defaulted for local/dev usage)
AWS_REGION = os.getenv("AWS_REGION", "eu-west-1")

# These are injected via environment variables
QUEUE_URL = os.getenv("SQS_QUEUE_URL")
TABLE_NAME = os.getenv("DYNAMODB_TABLE")

# SQS client for async task messaging
sqs = boto3.client("sqs", region_name=AWS_REGION)

# DynamoDB client for task state & result storage
dynamodb = boto3.client("dynamodb", region_name=AWS_REGION)
