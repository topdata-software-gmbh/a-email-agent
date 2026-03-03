"""Slack Notification Service."""

from typing import Protocol

from ai_email_agent.models import EmailMessage


class SlackClient(Protocol):
    """Protocol for Slack client implementations."""

    def send_message(self, message: str) -> bool:
        """Send a message to Slack."""
        ...


class SlackNotificationService:
    """Service for sending Slack notifications."""

    def __init__(self, slack_client: SlackClient) -> None:
        """Initialize with a Slack client."""
        self._slack_client = slack_client

    def notify_critical_email(self, email: EmailMessage) -> bool:
        """Send notification about a critical email."""
        message = self._format_critical_message(email)
        return self._slack_client.send_message(message)

    def _format_critical_message(self, email: EmailMessage) -> str:
        """Format a critical email notification message."""
        return (
            f":warning: *CRITICAL EMAIL ALERT* :warning:\n\n"
            f"*From:* {email.sender}\n"
            f"*Subject:* {email.subject}\n\n"
            f"*Preview:* {email.body[:200]}..."
        )
