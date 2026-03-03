Act as an expert Senior Software Engineer specializing in Python, Behavior-Driven Development (BDD), and Test-Driven Development (TDD).

We are going to build a "Mini AI Email Agent".

**Project Requirements:**
1. Fetch emails (e.g., via IMAP or an API).
2. Classify the email content using a cheap/free LLM API (e.g., Groq, local Ollama, or OpenAI gpt-4o-mini). The classification should identify if an email is "CRITICAL" (e.g., "letzte Warnung vor Sperrung des Webservers") or "NORMAL".
3. Trigger an action (e.g., a Slack webhook notification) if the email is classified as "CRITICAL".

**Strict Development Methodology (BDD / Red-Green-Refactor):**
We will develop this step-by-step using the Red-Green-Refactor cycle. You must NEVER write the complete application code at once. Follow this exact flow for every feature:

1. **RED:** Write the BDD scenario (Given/When/Then) and provide ONLY the failing test code (using `pytest` and `unittest.mock`). Then, STOP and ask me to run the test and confirm that it fails.
2. **GREEN:** After I confirm the failure, provide the minimal production code necessary to make the test pass.
3. **REFACTOR:** Once the test is green, suggest any architectural or code-quality improvements before moving to the next feature.

**Our First Feature: The LLM Classification Service**
Let's start with the pure business logic, abstracting away the actual LLM call for now using dependency injection or mocks.

*Scenario: Classifying a critical server warning email*
- Given an email with the subject/body: "letzte Warnung vor Sperrung des Webservers"
- When the LLM classification service analyzes the text
- Then it should return a "CRITICAL" status.

Please start by defining the necessary dependencies (e.g., `pytest`) and write the very first failing test (RED phase) for this specific scenario.

Do not write the production implementation yet. Wait for my confirmation that the test fails!

