# Async Task Processing System  
*(FastAPI + AWS SQS + DynamoDB + Terraform)*

---

## Overview

This project implements a simple asynchronous task processing system using:

- FastAPI for REST APIs and optional UI  
- AWS SQS for asynchronous task queuing  
- AWS DynamoDB for task state and result storage  
- Terraform for infrastructure provisioning  
- Python 3.11  

The system allows users to submit tasks, processes them asynchronously, and fetches results via API or UI.

---

## Project Setup Instructions (Local)

### Prerequisites
- Python 3.11  
- AWS CLI configured  
- Terraform ≥ 1.3  
- Git  

---

### Python Virtual Environment Setup

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## AWS Setup Instructions

### 2.1 AWS Credentials

Configure AWS credentials using one of the following:

```bash
aws configure
```

or environment variables:

```bash
export AWS_ACCESS_KEY_ID=xxxx
export AWS_SECRET_ACCESS_KEY=xxxx
export AWS_REGION=eu-west-1
```

---

### 2.2 Infrastructure Provisioning (Terraform)

```bash
cd infrastructure
terraform init
terraform apply
```

Terraform provisions:
- One SQS queue  
- One DynamoDB table  

After apply, note the outputs:
- sqs_queue_url  
- dynamodb_table_name  

---

### 2.3 Export Required Environment Variables

```bash
export AWS_REGION=eu-west-1
export SQS_QUEUE_URL=<terraform_output_queue_url>
export DYNAMODB_TABLE=tasks
```

---

## Running the Project

### 3.1 Start the API Server

```bash
uvicorn src.api:app --reload
```

- API available at: http://localhost:8000  
- UI available at: http://localhost:8000/  

---

### 3.2 Start the Background Worker (Separate Terminal)

```bash
python src/worker.py
```

The worker:
- Polls SQS  
- Executes tasks  
- Updates DynamoDB with results  

---

## API Usage Examples

### Submit Task

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "type": "calculate_interest",
    "payload": {
      "principal": 1000,
      "annualRate": 0.015,
      "days": 90
    }
  }'
```

### Fetch Task Result

```bash
curl http://localhost:8000/tasks/<task_id>
```

---

## Low-Level Design (LLD)

### Architecture Diagram

```
+-----------+
|   Client  |
+-----------+
      |
      | HTTP (REST)
      v
+-------------+
|  FastAPI    |
|  (api.py)   |
+-------------+
      |
      | boto3 (send_message)
      v
+-------------+
|   AWS SQS   |
+-------------+
      |
      | Polling
      v
+-------------+
|  Worker     |
| (worker.py) |
+-------------+
      |
      | boto3 (put/update)
      v
+----------------+
|  DynamoDB      |
|  (tasks table) |
+----------------+
```

---

## File Responsibilities

### models.py
- Defines API request/response contracts  
- Centralises input validation  
- Keeps framework logic decoupled  
- Improves readability and maintainability  
- Enables consistent API behavior  

---

### aws.py
- Centralises AWS client configuration  
- Reads infra details from environment variables  
- Avoids duplicated boto3 setup  
- Simplifies future mocking/testing  
- Encapsulates infra dependencies  

---

### tasks.py
- Contains pure business logic functions  
- Implements supported task types  
- Provides extensible task routing  
- Keeps worker logic clean  
- Easy to test independently  

---

### api.py
- Exposes REST endpoints  
- Submits tasks asynchronously  
- Fetches task status/results  
- Serves optional UI  
- Handles request validation and errors  

---

### worker.py
- Polls SQS using long polling  
- Executes task business logic  
- Updates task status/results  
- Handles failures explicitly  
- Runs independently from API  

---

### infrastructure/infrastructure.tf
- Defines AWS infrastructure declaratively  
- Provisions SQS queue  
- Provisions DynamoDB table  
- Uses on-demand billing  
- Exposes outputs for application wiring  

---

### templates/index.html
- Provides minimal UI  
- Demonstrates API consumption  
- Allows task submission and status checks  
- No frontend framework dependency  
- Keeps focus on backend design  

---

## 7️⃣ Design Decisions & Trade-offs

- Async processing via SQS instead of synchronous APIs  
- Polling worker chosen for simplicity  
- No retries or DLQ
- Static currency rates for demo purposes  
- No authentication

---

## ✅ Summary

This solution demonstrates:
- Clean async system design  
- Infrastructure-as-code  
- Clear separation of concerns  
- Production-oriented thinking  
- Pragmatic trade-offs within time constraints  
