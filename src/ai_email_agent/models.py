"""Domain models for the AI Email Agent."""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ClassificationStatus(str, Enum):
    """Classification status for emails."""

    CRITICAL = "CRITICAL"
    NORMAL = "NORMAL"


@dataclass
class EmailMessage:
    """Represents an email message."""

    message_id: str
    subject: str
    body: str
    sender: str
    recipient: str
    timestamp: Optional[str] = None


@dataclass
class ClassificationResult:
    """Result of classifying an email."""

    status: ClassificationStatus
    confidence: float
    reasoning: Optional[str] = None
