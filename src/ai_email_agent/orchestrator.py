"""Email Processing Orchestrator."""

from typing import List

from ai_email_agent.classification_service import LLMClassificationService
from ai_email_agent.email_service import EmailFetchingService
from ai_email_agent.models import ClassificationStatus, EmailMessage
from ai_email_agent.notification_service import SlackNotificationService


class EmailProcessingResult:
    """Result of processing emails."""

    def __init__(self) -> None:
        """Initialize result."""
        self.processed: List[EmailMessage] = []
        self.critical: List[EmailMessage] = []
        self.notified: List[EmailMessage] = []


class EmailOrchestrator:
    """Orchestrates the email processing workflow."""

    def __init__(
        self,
        email_service: EmailFetchingService,
        classification_service: LLMClassificationService,
        notification_service: SlackNotificationService,
    ) -> None:
        """Initialize with required services."""
        self._email_service = email_service
        self._classification_service = classification_service
        self._notification_service = notification_service

    def process_unread_emails(self, limit: int = 10) -> EmailProcessingResult:
        """Process unread emails and notify on critical ones."""
        result = EmailProcessingResult()
        emails = self._email_service.fetch_unread(limit)

        for email in emails:
            result.processed.append(email)
            classification = self._classification_service.classify(email)

            if classification.status == ClassificationStatus.CRITICAL:
                result.critical.append(email)
                notified = self._notification_service.notify_critical_email(email)
                if notified:
                    result.notified.append(email)

            self._email_service.mark_processed(email.message_id)

        return result
