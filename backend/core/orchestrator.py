"""Task Orchestrator - Manages workflow execution."""
from typing import Any, Dict, List, Optional
from enum import Enum
import uuid
from datetime import datetime

class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class Orchestrator:
    """Orchestrator for managing task execution workflows."""
    def __init__(self) -> None:
        self.id = str(uuid.uuid4())
        self.created_at = datetime.utcnow()
        self.active_workflows: Dict[str, Dict[str, Any]] = {}
    
    async def execute_workflow(self, tasks: List[Dict[str, Any]], context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        workflow_id = str(uuid.uuid4())
        self.active_workflows[workflow_id] = {
            "status": TaskStatus.RUNNING,
            "tasks": tasks,
            "context": context or {},
            "started_at": datetime.utcnow(),
        }
        return {"workflow_id": workflow_id, "status": "started"}
    
    async def cancel_workflow(self, workflow_id: str) -> Dict[str, Any]:
        if workflow_id in self.active_workflows:
            self.active_workflows[workflow_id]["status"] = TaskStatus.CANCELLED
            return {"workflow_id": workflow_id, "status": "cancelled"}
        return {"error": "Workflow not found"}