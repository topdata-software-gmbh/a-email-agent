"""LLM Classification Service for email analysis."""

from typing import Protocol

from ai_email_agent.models import ClassificationResult, ClassificationStatus, EmailMessage


class LLMClient(Protocol):
    """Protocol for LLM client implementations."""

    def classify_email(self, subject: str, body: str) -> ClassificationResult:
        """Classify an email using LLM."""
        ...


class LLMClassificationService:
    """Service for classifying emails using an LLM."""

    def __init__(self, llm_client: LLMClient) -> None:
        """Initialize with an LLM client."""
        self._llm_client = llm_client

    def classify(self, email: EmailMessage) -> ClassificationResult:
        """Classify an email and return the classification result."""
        return self._llm_client.classify_email(email.subject, email.body)
