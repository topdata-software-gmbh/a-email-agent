"""Tests for Slack Notification Service - BDD/TDD approach."""

from unittest.mock import MagicMock

import pytest

from ai_email_agent.models import EmailMessage
from ai_email_agent.notification_service import SlackNotificationService


class TestSlackNotificationService:
    """BDD scenarios for Slack Notification Service."""

    def test_notify_critical_email_success(self) -> None:
        """
        Scenario: Successfully sending notification for critical email
        
        Given a critical email from "admin@example.com" with subject "Server Down"
        When the notification service sends a Slack notification
        Then it should return True and format the message correctly
        """
        # Arrange - Given
        mock_slack = MagicMock()
        mock_slack.send_message.return_value = True
        
        service = SlackNotificationService(slack_client=mock_slack)
        email = EmailMessage(
            message_id="critical001",
            subject="Server Down",
            body="The production server is not responding. Immediate action required.",
            sender="admin@example.com",
            recipient="ops@company.com"
        )
        
        # Act - When
        result = service.notify_critical_email(email)
        
        # Assert - Then
        assert result is True
        mock_slack.send_message.assert_called_once()
        call_args = mock_slack.send_message.call_args[0][0]
        assert ":warning:" in call_args
        assert "CRITICAL EMAIL ALERT" in call_args
        assert "admin@example.com" in call_args
        assert "Server Down" in call_args
        assert "production server is not responding" in call_args

    def test_notify_critical_email_failure(self) -> None:
        """
        Scenario: Failed Slack notification
        
        Given a critical email
        When the Slack API returns an error
        Then the notification service should return False
        """
        # Arrange
        mock_slack = MagicMock()
        mock_slack.send_message.return_value = False
        
        service = SlackNotificationService(slack_client=mock_slack)
        email = EmailMessage(
            message_id="critical002",
            subject="Security Alert",
            body="Suspicious activity detected.",
            sender="security@example.com",
            recipient="ops@company.com"
        )
        
        # Act
        result = service.notify_critical_email(email)
        
        # Assert
        assert result is False

    def test_notification_message_formatting(self) -> None:
        """
        Scenario: Message formatting for critical notification
        
        Given a critical email with a very long body
        When the notification service formats the message
        Then it should truncate the body to a reasonable length
        """
        # Arrange
        mock_slack = MagicMock()
        mock_slack.send_message.return_value = True
        
        service = SlackNotificationService(slack_client=mock_slack)
        long_body = "A" * 1000  # Very long body
        email = EmailMessage(
            message_id="critical003",
            subject="Long message",
            body=long_body,
            sender="system@example.com",
            recipient="ops@company.com"
        )
        
        # Act
        service.notify_critical_email(email)
        
        # Assert
        call_args = mock_slack.send_message.call_args[0][0]
        assert len(call_args) < len(long_body) + 200  # Should be truncated
        assert "..." in call_args  # Should have ellipsis
