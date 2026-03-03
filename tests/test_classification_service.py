"""Tests for LLM Classification Service - BDD/TDD approach."""

from unittest.mock import MagicMock

import pytest

from ai_email_agent.classification_service import LLMClassificationService
from ai_email_agent.models import ClassificationResult, ClassificationStatus, EmailMessage


class TestLLMClassificationService:
    """BDD scenarios for LLM Classification Service."""

    def test_classify_critical_server_warning_email(self) -> None:
        """
        Scenario: Classifying a critical server warning email
        
        Given an email with the subject/body: "letzte Warnung vor Sperrung des Webservers"
        When the LLM classification service analyzes the text
        Then it should return a "CRITICAL" status
        """
        # Arrange - Given
        mock_llm = MagicMock()
        expected_result = ClassificationResult(
            status=ClassificationStatus.CRITICAL,
            confidence=0.95,
            reasoning="Server shutdown warning detected"
        )
        mock_llm.classify_email.return_value = expected_result
        
        service = LLMClassificationService(llm_client=mock_llm)
        email = EmailMessage(
            message_id="12345",
            subject="letzte Warnung vor Sperrung des Webservers",
            body="Ihr Webserver wird in 24 Stunden gesperrt. Bitte reagieren Sie umgehend.",
            sender="hosting@example.com",
            recipient="admin@company.com"
        )
        
        # Act - When
        result = service.classify(email)
        
        # Assert - Then
        assert result.status == ClassificationStatus.CRITICAL
        mock_llm.classify_email.assert_called_once_with(
            "letzte Warnung vor Sperrung des Webservers",
            "Ihr Webserver wird in 24 Stunden gesperrt. Bitte reagieren Sie umgehend."
        )

    def test_classify_normal_email(self) -> None:
        """
        Scenario: Classifying a normal newsletter email
        
        Given an email with promotional content
        When the LLM classification service analyzes the text
        Then it should return a "NORMAL" status
        """
        # Arrange
        mock_llm = MagicMock()
        expected_result = ClassificationResult(
            status=ClassificationStatus.NORMAL,
            confidence=0.88,
            reasoning="Promotional newsletter"
        )
        mock_llm.classify_email.return_value = expected_result
        
        service = LLMClassificationService(llm_client=mock_llm)
        email = EmailMessage(
            message_id="67890",
            subject="Our weekly newsletter - 20% off everything!",
            body="Get amazing deals this week on all our products.",
            sender="newsletter@shop.com",
            recipient="user@company.com"
        )
        
        # Act
        result = service.classify(email)
        
        # Assert
        assert result.status == ClassificationStatus.NORMAL

    def test_classify_with_low_confidence(self) -> None:
        """
        Scenario: Classification with low confidence
        
        Given an email with ambiguous content
        When the LLM classification service analyzes the text
        Then it should return a result with confidence level
        """
        # Arrange
        mock_llm = MagicMock()
        expected_result = ClassificationResult(
            status=ClassificationStatus.NORMAL,
            confidence=0.52,
            reasoning="Ambiguous content, leaning normal"
        )
        mock_llm.classify_email.return_value = expected_result
        
        service = LLMClassificationService(llm_client=mock_llm)
        email = EmailMessage(
            message_id="11111",
            subject="Important update regarding your account",
            body="Please review your account settings.",
            sender="info@service.com",
            recipient="user@company.com"
        )
        
        # Act
        result = service.classify(email)
        
        # Assert
        assert result.confidence == 0.52
        assert result.status == ClassificationStatus.NORMAL
