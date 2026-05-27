"""Cache management and integration."""
from typing import Any, Dict, Optional
import redis
import os

class CacheManager:
    """Manages caching operations."""
    def __init__(self, redis_url: Optional[str] = None) -> None:
        self.redis_url = redis_url or os.getenv("REDIS_URL", "redis://localhost:6379/0")
        self.client: Optional[redis.Redis] = None
        self.ttl = int(os.getenv("CACHE_TTL", 3600))
    
    def connect(self) -> bool:
        try:
            self.client = redis.from_url(self.redis_url, decode_responses=True)
            self.client.ping()
            return True
        except Exception as e:
            print(f"Redis connection failed: {e}")
            return False
    
    def get(self, key: str) -> Optional[Any]:
        if not self.client:
            self.connect()
        try:
            return self.client.get(key)
        except Exception:
            return None