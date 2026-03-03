"""Tests for Email Orchestrator - BDD/TDD approach."""

from unittest.mock import MagicMock

import pytest

from ai_email_agent.classification_service import LLMClassificationService
from ai_email_agent.email_service import EmailFetchingService
from ai_email_agent.models import ClassificationResult, ClassificationStatus, EmailMessage
from ai_email_agent.notification_service import SlackNotificationService
from ai_email_agent.orchestrator import EmailOrchestrator, EmailProcessingResult


class TestEmailOrchestrator:
    """BDD scenarios for Email Orchestrator."""

    def test_process_unread_emails_with_critical_and_normal(self) -> None:
        """
        Scenario: Processing mix of critical and normal emails
        
        Given 2 unread emails: 1 critical and 1 normal
        When the orchestrator processes the emails
        Then it should classify both, notify for critical, and mark all as processed
        """
        # Arrange - Given
        critical_email = EmailMessage(
            message_id="critical001",
            subject="Server Down",
            body="Production server is not responding",
            sender="alert@example.com",
            recipient="ops@company.com"
        )
        normal_email = EmailMessage(
            message_id="normal001",
            subject="Weekly Newsletter",
            body="Here is your weekly update",
            sender="newsletter@example.com",
            recipient="user@company.com"
        )
        
        mock_email_service = MagicMock(spec=EmailFetchingService)
        mock_email_service.fetch_unread.return_value = [critical_email, normal_email]
        
        mock_classification = MagicMock(spec=LLMClassificationService)
        mock_classification.classify.side_effect = [
            ClassificationResult(
                status=ClassificationStatus.CRITICAL,
                confidence=0.95,
                reasoning="Server down alert"
            ),
            ClassificationResult(
                status=ClassificationStatus.NORMAL,
                confidence=0.88,
                reasoning="Newsletter"
            )
        ]
        
        mock_notification = MagicMock(spec=SlackNotificationService)
        mock_notification.notify_critical_email.return_value = True
        
        orchestrator = EmailOrchestrator(
            email_service=mock_email_service,
            classification_service=mock_classification,
            notification_service=mock_notification
        )
        
        # Act - When
        result = orchestrator.process_unread_emails(limit=10)
        
        # Assert - Then
        assert len(result.processed) == 2
        assert len(result.critical) == 1
        assert len(result.notified) == 1
        assert result.critical[0].message_id == "critical001"
        
        # Verify interactions
        mock_email_service.fetch_unread.assert_called_once_with(10)
        mock_classification.classify.assert_any_call(critical_email)
        mock_classification.classify.assert_any_call(normal_email)
        mock_notification.notify_critical_email.assert_called_once_with(critical_email)
        assert mock_email_service.mark_processed.call_count == 2

    def test_process_only_critical_emails(self) -> None:
        """
        Scenario: Processing only critical emails
        
        Given 2 unread emails both classified as critical
        When the orchestrator processes the emails
        Then it should notify for both and mark all as processed
        """
        # Arrange
        email1 = EmailMessage(
            message_id="crit001",
            subject="Critical Alert 1",
            body="Critical issue 1",
            sender="alert@example.com",
            recipient="ops@company.com"
        )
        email2 = EmailMessage(
            message_id="crit002",
            subject="Critical Alert 2",
            body="Critical issue 2",
            sender="security@example.com",
            recipient="ops@company.com"
        )
        
        mock_email_service = MagicMock(spec=EmailFetchingService)
        mock_email_service.fetch_unread.return_value = [email1, email2]
        
        mock_classification = MagicMock(spec=LLMClassificationService)
        mock_classification.classify.return_value = ClassificationResult(
            status=ClassificationStatus.CRITICAL,
            confidence=0.95,
            reasoning="Critical"
        )
        
        mock_notification = MagicMock(spec=SlackNotificationService)
        mock_notification.notify_critical_email.return_value = True
        
        orchestrator = EmailOrchestrator(
            email_service=mock_email_service,
            classification_service=mock_classification,
            notification_service=mock_notification
        )
        
        # Act
        result = orchestrator.process_unread_emails()
        
        # Assert
        assert len(result.processed) == 2
        assert len(result.critical) == 2
        assert len(result.notified) == 2
        assert mock_notification.notify_critical_email.call_count == 2

    def test_process_no_emails(self) -> None:
        """
        Scenario: Processing with no unread emails
        
        Given no unread emails
        When the orchestrator processes emails
        Then it should return empty result
        """
        # Arrange
        mock_email_service = MagicMock(spec=EmailFetchingService)
        mock_email_service.fetch_unread.return_value = []
        
        mock_classification = MagicMock(spec=LLMClassificationService)
        mock_notification = MagicMock(spec=SlackNotificationService)
        
        orchestrator = EmailOrchestrator(
            email_service=mock_email_service,
            classification_service=mock_classification,
            notification_service=mock_notification
        )
        
        # Act
        result = orchestrator.process_unread_emails()
        
        # Assert
        assert len(result.processed) == 0
        assert len(result.critical) == 0
        assert len(result.notified) == 0
        mock_classification.classify.assert_not_called()
        mock_notification.notify_critical_email.assert_not_called()
        mock_email_service.mark_processed.assert_not_called()

    def test_notification_failure_handling(self) -> None:
        """
        Scenario: Handling notification failures
        
        Given 1 critical email where Slack notification fails
        When the orchestrator processes the email
        Then it should still mark as processed but not add to notified list
        """
        # Arrange
        critical_email = EmailMessage(
            message_id="crit001",
            subject="Server Down",
            body="Critical issue",
            sender="alert@example.com",
            recipient="ops@company.com"
        )
        
        mock_email_service = MagicMock(spec=EmailFetchingService)
        mock_email_service.fetch_unread.return_value = [critical_email]
        
        mock_classification = MagicMock(spec=LLMClassificationService)
        mock_classification.classify.return_value = ClassificationResult(
            status=ClassificationStatus.CRITICAL,
            confidence=0.95
        )
        
        mock_notification = MagicMock(spec=SlackNotificationService)
        mock_notification.notify_critical_email.return_value = False
        
        orchestrator = EmailOrchestrator(
            email_service=mock_email_service,
            classification_service=mock_classification,
            notification_service=mock_notification
        )
        
        # Act
        result = orchestrator.process_unread_emails()
        
        # Assert
        assert len(result.processed) == 1
        assert len(result.critical) == 1
        assert len(result.notified) == 0  # Not added due to failure
        mock_email_service.mark_processed.assert_called_once_with("crit001")

    def test_only_normal_emails_no_notifications(self) -> None:
        """
        Scenario: Processing only normal emails
        
        Given 2 unread emails both classified as normal
        When the orchestrator processes the emails
        Then it should not send any notifications
        """
        # Arrange
        email1 = EmailMessage(
            message_id="norm001",
            subject="Newsletter",
            body="Weekly update",
            sender="news@example.com",
            recipient="user@company.com"
        )
        email2 = EmailMessage(
            message_id="norm002",
            subject="Update",
            body="System update completed",
            sender="admin@example.com",
            recipient="user@company.com"
        )
        
        mock_email_service = MagicMock(spec=EmailFetchingService)
        mock_email_service.fetch_unread.return_value = [email1, email2]
        
        mock_classification = MagicMock(spec=LLMClassificationService)
        mock_classification.classify.return_value = ClassificationResult(
            status=ClassificationStatus.NORMAL,
            confidence=0.90
        )
        
        mock_notification = MagicMock(spec=SlackNotificationService)
        
        orchestrator = EmailOrchestrator(
            email_service=mock_email_service,
            classification_service=mock_classification,
            notification_service=mock_notification
        )
        
        # Act
        result = orchestrator.process_unread_emails()
        
        # Assert
        assert len(result.processed) == 2
        assert len(result.critical) == 0
        assert len(result.notified) == 0
        mock_notification.notify_critical_email.assert_not_called()
