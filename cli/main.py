"""Jarvis CLI main entry point."""
import typer
from typing import Optional

app = typer.Typer(name="jarvis", help="Jarvis AI Assistant - Command Line Interface", no_args_is_help=True)

@app.command()
def start(host: str = typer.Option("0.0.0.0", "--host", "-h"), port: int = typer.Option(8000, "--port", "-p"), workers: int = typer.Option(4, "--workers", "-w"), reload: bool = typer.Option(False, "--reload", "-r")) -> None:
    """Start Jarvis API server."""
    import uvicorn
    from backend.api.main import app as fastapi_app
    typer.echo(f"🚀 Starting Jarvis AI Assistant")
    typer.echo(f"   Host: {host}:{port}")
    uvicorn.run(fastapi_app, host=host, port=port, workers=workers if not reload else 1, reload=reload)

@app.command()
def status() -> None:
    """Check Jarvis service status."""
    typer.echo("🤖 Jarvis AI Assistant Status:")
    typer.echo("  Version: 0.1.0")
    typer.echo("  Status: Ready to run")

if __name__ == "__main__":
    app()