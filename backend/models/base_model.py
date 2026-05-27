"""Base Model - Abstract model class."""
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
import uuid
from datetime import datetime

class BaseModel(ABC):
    """Abstract base class for all AI models."""
    def __init__(self, name: str, model_type: str, version: str = "1.0.0") -> None:
        self.id = str(uuid.uuid4())
        self.name = name
        self.model_type = model_type
        self.version = version
        self.created_at = datetime.utcnow()
        self.is_loaded = False
    
    @abstractmethod
    async def load(self) -> bool:
        pass
    
    @abstractmethod
    async def predict(self, input_data: Any) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    async def train(self, training_data: List[Any]) -> Dict[str, Any]:
        pass