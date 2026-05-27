"""Test API endpoints."""
import pytest
from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_ready_check():
    """Test readiness check endpoint."""
    response = client.get("/api/ready")
    assert response.status_code == 200
    assert response.json()["ready"] is True

def test_create_task():
    """Test task creation endpoint."""
    task_data = {"description": "Test task", "priority": 5, "metadata": {"key": "value"}}
    response = client.post("/api/tasks", json=task_data)
    assert response.status_code == 200
    assert "task_id" in response.json()