"""Database integration and management."""
from typing import Any, Dict, Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
import os

Base = declarative_base()

class Database:
    """Database connection and management."""
    def __init__(self, database_url: Optional[str] = None) -> None:
        self.database_url = database_url or os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/jarvis")
        self.engine = None
        self.SessionLocal = None
    
    def connect(self) -> bool:
        try:
            self.engine = create_engine(self.database_url, pool_pre_ping=True, echo=False)
            self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
            return True
        except Exception as e:
            print(f"Database connection failed: {e}")
            return False
    
    def get_session(self) -> Session:
        if self.SessionLocal is None:
            self.connect()
        return self.SessionLocal()