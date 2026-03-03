"""Email Fetching Service for retrieving emails."""

from typing import List, Protocol

from ai_email_agent.models import EmailMessage


class EmailProvider(Protocol):
    """Protocol for email provider implementations."""

    def fetch_unread_emails(self, limit: int = 10) -> List[EmailMessage]:
        """Fetch unread emails from the provider."""
        ...

    def mark_as_read(self, message_id: str) -> None:
        """Mark an email as read."""
        ...


class EmailFetchingService:
    """Service for fetching emails from an email provider."""

    def __init__(self, provider: EmailProvider) -> None:
        """Initialize with an email provider."""
        self._provider = provider

    def fetch_unread(self, limit: int = 10) -> List[EmailMessage]:
        """Fetch unread emails."""
        return self._provider.fetch_unread_emails(limit)

    def mark_processed(self, message_id: str) -> None:
        """Mark an email as processed (read)."""
        self._provider.mark_as_read(message_id)
