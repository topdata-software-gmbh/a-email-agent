---
filename: "_ai/backlog/active/250303_2124__IMPLEMENTATION_PLAN__ai_email_agent.md"
title: "AI Email Agent Implementation Plan"
createdAt: 2025-03-03 21:24
updatedAt: 2025-03-03 21:24
status: completed
priority: high
tags: [python, ai, email, llm, slack, bdd, tdd]
estimatedComplexity: moderate
documentType: IMPLEMENTATION_PLAN
---

# AI Email Agent Implementation

## Problem Statement

Build a "Mini AI Email Agent" that:
1. Fetches emails (via IMAP or API)
2. Classifies email content using a cheap/free LLM API (Groq, Ollama, or OpenAI gpt-4o-mini)
3. Triggers a Slack webhook notification if the email is classified as "CRITICAL"

## Project Environment

- **Project Name**: AI Email Agent
- **Python Version**: 3.12+
- **Backend root**: src

## Conventions & Constraints

### Python Conventions

- **Type hints**: Mandatory for functions and class methods
- **Style**: Follow PEP8 and PEP257
- **Documentation**: Use docstrings for modules, classes, and functions
- **Naming**: snake_case for functions/variables, PascalCase for classes, UPPERCASE for constants
- **Imports**: Group in order: stdlib, third-party, local
- **Dependencies**: Use `uv` for dependency management, defined in `pyproject.toml`

### Testing Strategy

- **Framework**: pytest
- **Coverage**: Aim for at least 80%
- **Approach**: BDD/TDD (Red-Green-Refactor)
- **BDD Format**: Given/When/Then in docstrings
- **Mocking**: Use unittest.mock for external dependencies

### Code Quality

- **Formatter**: black (line-length 88)
- **Linter**: ruff
- **Type Checker**: mypy (strict mode)
- **Commands**: Use `uv run` for all tooling

## Implementation Phases

### Phase 1: Project Setup

**[NEW FILE] pyproject.toml**
- Build system with hatchling
- Dependencies: typer, rich, pydantic, python-dotenv, httpx
- Dev dependencies: pytest, pytest-cov, black, mypy, ruff
- Tool configurations for ruff, mypy, black, pytest

**[NEW FILE] src/ai_email_agent/__init__.py**
- Package initialization with version

**[NEW FILE] src/ai_email_agent/config.py**
- CLI_CONTEXT_SETTINGS for -h/--help support

### Phase 2: Domain Models

**[NEW FILE] src/ai_email_agent/models.py**
- `ClassificationStatus` enum (CRITICAL, NORMAL)
- `EmailMessage` dataclass (message_id, subject, body, sender, recipient, timestamp)
- `ClassificationResult` dataclass (status, confidence, reasoning)

### Phase 3: LLM Classification Service (Feature 1)

**RED Phase:**
**[NEW FILE] tests/test_classification_service.py**
- Test: `test_classify_critical_server_warning_email` - German server warning
- Test: `test_classify_normal_email` - Newsletter/promotional
- Test: `test_classify_with_low_confidence` - Ambiguous content
- All tests use mocked LLMClient protocol

**GREEN Phase:**
**[NEW FILE] src/ai_email_agent/classification_service.py**
- `LLMClient` Protocol defining `classify_email(subject, body) -> ClassificationResult`
- `LLMClassificationService` class with `classify(email) -> ClassificationResult`
- Dependency injection of LLMClient

### Phase 4: Email Fetching Service (Feature 2)

**RED Phase:**
**[NEW FILE] tests/test_email_service.py**
- Test: `test_fetch_unread_emails_success` - 3 unread emails
- Test: `test_fetch_unread_emails_empty_inbox` - No emails
- Test: `test_fetch_unread_with_limit` - Limit of 5
- Test: `test_mark_email_as_processed` - Mark as read

**GREEN Phase:**
**[NEW FILE] src/ai_email_agent/email_service.py**
- `EmailProvider` Protocol with `fetch_unread_emails(limit)` and `mark_as_read(message_id)`
- `EmailFetchingService` class
- Methods: `fetch_unread(limit)`, `mark_processed(message_id)`

### Phase 5: Slack Notification Service (Feature 3)

**RED Phase:**
**[NEW FILE] tests/test_notification_service.py**
- Test: `test_notify_critical_email_success` - Proper formatting
- Test: `test_notify_critical_email_failure` - API error handling
- Test: `test_notification_message_formatting` - Body truncation with ...

**GREEN Phase:**
**[NEW FILE] src/ai_email_agent/notification_service.py**
- `SlackClient` Protocol with `send_message(message) -> bool`
- `SlackNotificationService` class with `notify_critical_email(email)`
- Message formatting with emoji and structured layout
- Body truncation at 200 characters

### Phase 6: Email Orchestrator (Feature 4)

**RED Phase:**
**[NEW FILE] tests/test_orchestrator.py**
- Test: `test_process_unread_emails_with_critical_and_normal` - Mixed processing
- Test: `test_process_only_critical_emails` - All critical
- Test: `test_process_no_emails` - Empty inbox
- Test: `test_notification_failure_handling` - Failed notifications
- Test: `test_only_normal_emails_no_notifications` - No notifications sent

**GREEN Phase:**
**[NEW FILE] src/ai_email_agent/orchestrator.py**
- `EmailProcessingResult` class tracking processed, critical, notified lists
- `EmailOrchestrator` class
- `process_unread_emails(limit)` method implementing full workflow:
  1. Fetch unread emails
  2. Classify each email
  3. Notify on critical (if notification succeeds)
  4. Mark all as processed
  5. Return result with all lists populated

### Phase 7: CLI Entry Point

**[NEW FILE] src/ai_email_agent/cli.py**
- Typer CLI app with CLI_CONTEXT_SETTINGS
- Commands: `process` (with --limit, --dry-run), `version`
- Rich console output with colors
- Placeholder for future real implementations

### Phase 8: Testing Infrastructure

**[NEW FILE] tests/__init__.py**
- Tests package initialization

### Phase 9: Documentation

**[NEW FILE] README.md**
- Project overview and features
- Architecture description
- Project structure diagram
- Development setup instructions
- Usage examples
- BDD/TDD approach documentation

## SOLID Principles Applied

- **Single Responsibility**: Each service has one clear responsibility
- **Open/Closed**: Protocols allow extension without modification
- **Liskov Substitution**: Mock implementations are interchangeable with real ones
- **Interface Segregation**: Small, focused protocols (LLMClient, EmailProvider, SlackClient)
- **Dependency Inversion**: Services depend on protocols, not concrete implementations

## Verification Steps

1. Install dependencies: `uv pip install -e ".[dev]"`
2. Run tests: `uv run pytest` (all 14 tests should pass)
3. Check formatting: `uv run black . --check`
4. Check linting: `uv run ruff check .`
5. Type check: `uv run mypy src/`

## Future Enhancements

1. Implement concrete IMAP email provider
2. Implement concrete LLM client (Groq/OpenAI)
3. Implement concrete Slack webhook client
4. Add configuration file support (.env, YAML)
5. Add scheduling/cron job support
6. Add email filtering rules
7. Add notification retry logic
