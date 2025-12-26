"""
Defines request and response models for the API.
Keeping models separate makes validation explicit
and avoids tight coupling with framework logic.
"""

from pydantic import BaseModel
from typing import Dict, Any


class TaskRequest(BaseModel):
    """
    Represents the payload received when a client submits a task.

    - type: identifies the task to execute (e.g. convert_currency)
    - payload: arbitrary JSON data required for the task
    """
    type: str
    payload: Dict[str, Any]


class TaskResponse(BaseModel):
    """
    Standard response returned immediately after task submission.
    """
    task_id: str
    status: str
