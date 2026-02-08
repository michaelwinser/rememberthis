from typing import Annotated

import os
import subprocess

import typer
from rich.console import Console

from rememberthis.config import settings
from rememberthis.llm import ask as llm_ask
from rememberthis.store import append_entry, read_entries, read_log

app = typer.Typer(help="Personal item location tracker powered by local LLM.")
console = Console()


@app.command()
def tell(
    message: Annotated[str, typer.Argument(help="What to remember (e.g. 'the drill is in the garage').")],
) -> None:
    """Record where you put something.

    Examples:
        rememberthis tell "I put the drill in the garage"
        rememberthis tell "passport is in the top drawer"
    """
    append_entry(settings.log_file_path, message)
    console.print(f"[green]Noted:[/green] {message}")


@app.command()
def ask(
    question: Annotated[str, typer.Argument(help="Ask where something is.")],
) -> None:
    """Ask where something is.

    Examples:
        rememberthis ask "where is my drill?"
        rememberthis ask "where did I put my passport?"
    """
    log_content = read_log(settings.log_file_path)
    result = llm_ask(question, log_content, settings)
    console.print(result.response)


@app.command()
def log() -> None:
    """Show all recorded entries."""
    entries = read_entries(settings.log_file_path)
    if not entries:
        console.print("[dim]No entries yet.[/dim]")
        raise typer.Exit()
    for entry in entries:
        console.print(entry)


@app.command()
def edit() -> None:
    """Open the log file in your editor ($EDITOR, falls back to vi)."""
    editor = os.environ.get("EDITOR", "vi")
    path = settings.log_file_path
    path.parent.mkdir(parents=True, exist_ok=True)
    raise typer.Exit(subprocess.call([editor, str(path)]))


@app.command()
def config() -> None:
    """Show current configuration."""
    console.print(f"[bold]Log file:[/bold]    {settings.log_file_path}")
    console.print(f"[bold]Ollama model:[/bold] {settings.ollama_model}")
    console.print(f"[bold]Ollama host:[/bold]  {settings.ollama_host}")
