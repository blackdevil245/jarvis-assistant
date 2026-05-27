"""FastAPI application factory."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os

def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    app = FastAPI(
        title="Jarvis AI Assistant",
        description="Autonomous task automation and voice-driven assistant API",
        version="0.1.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )
    
    cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    @app.get("/api/health")
    async def health_check() -> JSONResponse:
        return JSONResponse({"status": "healthy", "service": "jarvis-assistant"}, status_code=200)
    
    @app.get("/api/ready")
    async def ready_check() -> JSONResponse:
        return JSONResponse({"ready": True, "service": "jarvis-assistant"}, status_code=200)
    
    return app