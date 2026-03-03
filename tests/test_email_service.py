"""Tests for Email Fetching Service - BDD/TDD approach."""

from datetime import datetime
from unittest.mock import MagicMock

import pytest

from ai_email_agent.email_service import EmailFetchingService
from ai_email_agent.models import EmailMessage


class TestEmailFetchingService:
    """BDD scenarios for Email Fetching Service."""

    def test_fetch_unread_emails_success(self) -> None:
        """
        Scenario: Fetching unread emails successfully
        
        Given there are 3 unread emails in the inbox
        When the email fetching service retrieves emails
        Then it should return all 3 unread emails
        """
        # Arrange - Given
        mock_provider = MagicMock()
        expected_emails = [
            EmailMessage(
                message_id="msg001",
                subject="Important: Server maintenance",
                body="Server will be down for maintenance tonight.",
                sender="admin@example.com",
                recipient="user@company.com",
                timestamp="2024-01-15T10:00:00"
            ),
            EmailMessage(
                message_id="msg002",
                subject="Weekly newsletter",
                body="Here is your weekly update.",
                sender="newsletter@example.com",
                recipient="user@company.com",
                timestamp="2024-01-15T09:30:00"
            ),
            EmailMessage(
                message_id="msg003",
                subject="Meeting reminder",
                body="Don't forget the meeting at 2pm.",
                sender="calendar@example.com",
                recipient="user@company.com",
                timestamp="2024-01-15T09:00:00"
            )
        ]
        mock_provider.fetch_unread_emails.return_value = expected_emails
        
        service = EmailFetchingService(provider=mock_provider)
        
        # Act - When
        result = service.fetch_unread(limit=10)
        
        # Assert - Then
        assert len(result) == 3
        assert result[0].message_id == "msg001"
        assert result[1].message_id == "msg002"
        assert result[2].message_id == "msg003"
        mock_provider.fetch_unread_emails.assert_called_once_with(10)

    def test_fetch_unread_emails_empty_inbox(self) -> None:
        """
        Scenario: Fetching from empty inbox
        
        Given there are no unread emails
        When the email fetching service retrieves emails
        Then it should return an empty list
        """
        # Arrange
        mock_provider = MagicMock()
        mock_provider.fetch_unread_emails.return_value = []
        
        service = EmailFetchingService(provider=mock_provider)
        
        # Act
        result = service.fetch_unread(limit=10)
        
        # Assert
        assert result == []
        assert len(result) == 0

    def test_fetch_unread_with_limit(self) -> None:
        """
        Scenario: Fetching with a limit
        
        Given there are 10 unread emails
        When the email fetching service retrieves emails with limit=5
        Then it should return only 5 emails
        """
        # Arrange
        mock_provider = MagicMock()
        expected_emails = [
            EmailMessage(
                message_id=f"msg{i:03d}",
                subject=f"Email {i}",
                body=f"Body of email {i}",
                sender=f"sender{i}@example.com",
                recipient="user@company.com"
            )
            for i in range(1, 6)
        ]
        mock_provider.fetch_unread_emails.return_value = expected_emails
        
        service = EmailFetchingService(provider=mock_provider)
        
        # Act
        result = service.fetch_unread(limit=5)
        
        # Assert
        assert len(result) == 5
        mock_provider.fetch_unread_emails.assert_called_once_with(5)

    def test_mark_email_as_processed(self) -> None:
        """
        Scenario: Marking an email as processed
        
        Given an email with ID "msg001"
        When the email is marked as processed
        Then the provider should mark it as read
        """
        # Arrange
        mock_provider = MagicMock()
        service = EmailFetchingService(provider=mock_provider)
        
        # Act
        service.mark_processed("msg001")
        
        # Assert
        mock_provider.mark_as_read.assert_called_once_with("msg001")
