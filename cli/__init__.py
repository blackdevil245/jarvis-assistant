"""Command-line interface for Jarvis."""
import typer
from typing import Optional

app = typer.Typer(name="jarvis", help="Jarvis AI Assistant - CLI tool", no_args_is_help=True)

@app.command()
def start(host: str = typer.Option("0.0.0.0", "--host", "-h"), port: int = typer.Option(8000, "--port", "-p"), reload: bool = typer.Option(False, "--reload", "-r")) -> None:
    """Start Jarvis AI Assistant server."""
    typer.echo(f"Starting Jarvis AI Assistant on {host}:{port}...")

@app.command()
def status() -> None:
    """Check Jarvis service status."""
    typer.echo("🤖 Jarvis AI Assistant Status: Ready")