"""Task Manager - Handles task queuing and scheduling."""
from typing import Any, Dict, List, Optional
from collections import deque
import uuid
from datetime import datetime

class TaskManager:
    """Manages task queuing, scheduling, and execution."""
    def __init__(self, max_queue_size: int = 1000) -> None:
        self.id = str(uuid.uuid4())
        self.task_queue: deque = deque(maxlen=max_queue_size)
        self.completed_tasks: Dict[str, Dict[str, Any]] = {}
        self.failed_tasks: Dict[str, Dict[str, Any]] = {}
    
    def add_task(self, task_type: str, description: str, priority: int = 5, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        task_id = str(uuid.uuid4())
        task = {
            "id": task_id,
            "type": task_type,
            "description": description,
            "priority": priority,
            "metadata": metadata or {},
            "created_at": datetime.utcnow(),
            "status": "queued",
        }
        self.task_queue.append(task)
        return {"task_id": task_id, "status": "queued"}
    
    def get_next_task(self) -> Optional[Dict[str, Any]]:
        if self.task_queue:
            return self.task_queue.popleft()
        return None