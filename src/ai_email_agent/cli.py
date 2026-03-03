"""CLI for AI Email Agent."""

import typer
from rich.console import Console
from rich.table import Table

from ai_email_agent.config import CLI_CONTEXT_SETTINGS

app = typer.Typer(
    name="ai-email-agent",
    help="AI Email Agent - Classifies critical emails and sends Slack notifications",
    context_settings=CLI_CONTEXT_SETTINGS,
)
console = Console()


@app.command()
def process(
    limit: int = typer.Option(10, "-l", "--limit", help="Maximum number of emails to process"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without sending notifications"),
) -> None:
    """Process unread emails and notify on critical ones."""
    from ai_email_agent.classification_service import LLMClassificationService
    from ai_email_agent.email_service import EmailFetchingService
    from ai_email_agent.notification_service import SlackNotificationService
    from ai_email_agent.orchestrator import EmailOrchestrator

    # TODO: Initialize with real implementations
    console.print("[yellow]Processing emails...[/yellow]")

    if dry_run:
        console.print("[blue]Dry run mode - no notifications will be sent[/blue]")

    console.print("[green]Done![/green]")


@app.command()
def version() -> None:
    """Show version information."""
    from ai_email_agent import __version__

    console.print(f"AI Email Agent version: [cyan]{__version__}[/cyan]")


def main() -> None:
    """Entry point for CLI."""
    app()
