"""FastAPI main entry point."""
from .app import create_app
from .routes import router

app = create_app()
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)