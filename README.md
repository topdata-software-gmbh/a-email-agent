# AI Email Agent

A Mini AI Email Agent that classifies critical emails and sends Slack notifications.

## Features

1. **Email Fetching** - Retrieves unread emails via IMAP or API
2. **LLM Classification** - Uses LLM to classify emails as CRITICAL or NORMAL
3. **Slack Notifications** - Sends webhook notifications for critical emails
4. **Orchestrated Workflow** - End-to-end email processing pipeline

## Architecture

The project follows BDD/TDD methodology with:
- Protocol-based abstractions for all external services
- Dependency injection for testability
- Clear separation of concerns

### Project Structure

```
src/ai_email_agent/
├── __init__.py              # Package initialization
├── models.py                # Domain models (EmailMessage, ClassificationResult)
├── classification_service.py # LLM classification logic
├── email_service.py         # Email fetching logic
├── notification_service.py  # Slack notification logic
├── orchestrator.py          # Workflow orchestration
├── cli.py                   # Command-line interface
└── config.py                # Configuration settings

tests/
├── __init__.py
├── test_classification_service.py  # BDD tests for classification
├── test_email_service.py           # BDD tests for email fetching
├── test_notification_service.py    # BDD tests for notifications
└── test_orchestrator.py          # BDD tests for orchestration
```

## Development

### Setup

```bash
# Create virtual environment
uv venv

# Activate and install dependencies
source .venv/bin/activate && uv pip install -e ".[dev]"
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=ai_email_agent

# Run specific test file
uv run pytest tests/test_classification_service.py -v
```

### Code Quality

```bash
# Format code
uv run black .

# Lint code
uv run ruff check .

# Type check
uv run mypy src/
```

## Usage

```bash
# Show version
uv run ai-email-agent version

# Process emails (when fully implemented)
uv run ai-email-agent process --limit 10

# Dry run mode (no notifications sent)
uv run ai-email-agent process --dry-run
```

## BDD/TDD Approach

Each feature was developed using the Red-Green-Refactor cycle:

1. **RED**: Write failing test with BDD scenario (Given/When/Then)
2. **GREEN**: Implement minimal production code to pass the test
3. **REFACTOR**: Improve code quality while maintaining green tests

### Example BDD Scenario

```python
def test_classify_critical_server_warning_email(self) -> None:
    """
    Scenario: Classifying a critical server warning email
    
    Given an email with the subject/body: "letzte Warnung vor Sperrung des Webservers"
    When the LLM classification service analyzes the text
    Then it should return a "CRITICAL" status
    """
```

## License

MIT
