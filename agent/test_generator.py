# ============================================================
# agent/test_generator.py — AI-powered Test Agent
# ============================================================
# This is the brain of the operation.
# It uses Claude AI to:
#   1. Analyse a webpage and generate test cases
#   2. Generate smart test data (valid/invalid inputs)
#   3. Look at failing tests and suggest fixes
#
# HOW IT WORKS:
#   - We send Claude a description of the page
#   - Claude replies with test cases as Python code
#   - We save and run that code automatically
# ============================================================

import os
import json
import anthropic
from dotenv import load_dotenv

# Load the ANTHROPIC_API_KEY from your .env file
load_dotenv()


class TestAgent:
    """AI agent that generates and fixes Playwright tests using Claude."""

    def __init__(self):
        # Initialize the Anthropic client — it auto-reads ANTHROPIC_API_KEY
        self.client = anthropic.Anthropic()
        self.model = "claude-opus-4-5"

    # ----------------------------------------------------------
    # 1. GENERATE TEST CASES
    # ----------------------------------------------------------
    # We describe the page to Claude and ask it to write tests.
    # Claude returns Python pytest code we can run directly.
    # ----------------------------------------------------------

    def generate_tests(self, page_description: str, existing_tests: str = "") -> str:
        """
        Ask Claude to generate Playwright test cases for a given page.

        Args:
            page_description: What the page does and what elements it has
            existing_tests: Optional — existing tests so Claude doesn't duplicate

        Returns:
            Python pytest code as a string
        """
        print("\n🤖 Agent: Generating test cases with Claude AI...")

        prompt = f"""You are an expert QA automation engineer.

I need you to write Playwright test cases in Python for the following page:

PAGE DESCRIPTION:
{page_description}

EXISTING TESTS (do not duplicate these):
{existing_tests if existing_tests else "None yet"}

REQUIREMENTS:
- Use pytest and Playwright sync API
- Follow the Page Object Model pattern
- Use the LoginPage class which has these methods:
    - navigate()
    - login(username, password)
    - enter_username(username)
    - enter_password(password)
    - click_submit()
    - expect_login_success()
    - expect_error(message)
- The fixture name for the page object is: login_page
- Follow AAA pattern (Arrange, Act, Assert)
- Include edge cases and negative tests
- Add clear docstrings explaining each test

Return ONLY the Python test code, no explanation, no markdown fences.
Start directly with import statements."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        generated_code = message.content[0].text
        print("✅ Agent: Test cases generated successfully!")
        return generated_code

    # ----------------------------------------------------------
    # 2. GENERATE TEST DATA
    # ----------------------------------------------------------
    # Claude generates realistic valid and invalid test data
    # so our tests cover many real-world scenarios.
    # ----------------------------------------------------------

    def generate_test_data(self) -> dict:
        """
        Ask Claude to generate smart test data for login testing.

        Returns:
            Dictionary with valid and invalid usernames/passwords
        """
        print("\n🤖 Agent: Generating smart test data...")

        prompt = """Generate test data for login form testing.
                Return ONLY this exact JSON, no extra fields, no explanation:
                {
                    "valid": {"username": "student", "password": "Password123"},
                    "invalid_passwords": ["wrong", "PASSWORD123", "password123", "", " "],
                    "invalid_usernames": ["wrong_user", "STUDENT", "student ", "", "admin"],
                    "sql_injection": ["' OR '1'='1", "admin'--"],
                    "special_characters": ["pässwörd", "<script>alert(1)</script>"]
                }"""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )

        raw = message.content[0].text.strip()
        print(f"\n🔍 DEBUG - Raw response from Claude:\n{raw}\n")

        # Clean up markdown fences
        if "```json" in raw:
            raw = raw.split("```json")[1].split("```")[0].strip()
        elif "```" in raw:
            raw = raw.split("```")[1].split("```")[0].strip()

        # Find JSON object boundaries
        start = raw.find("{")
        end = raw.rfind("}") + 1
        raw = raw[start:end]

        print(f"\n🔍 DEBUG - Cleaned JSON:\n{raw}\n")

        data = json.loads(raw)
        print("✅ Agent: Test data generated successfully!")
        return data

    # ----------------------------------------------------------
    # 3. FIX FAILING TESTS
    # ----------------------------------------------------------
    # If a test fails, we send the error to Claude and ask
    # it to diagnose the problem and suggest a fix.
    # ----------------------------------------------------------

    def fix_failing_test(self, test_code: str, error_message: str) -> str:
        """
        Ask Claude to diagnose and fix a failing test.

        Args:
            test_code: The test code that failed
            error_message: The error/traceback from pytest

        Returns:
            Fixed Python test code
        """
        print("\n🤖 Agent: Analysing failing test and generating fix...")

        prompt = f"""You are an expert QA automation engineer debugging a failing Playwright test.

FAILING TEST CODE:
{test_code}

ERROR MESSAGE:
{error_message}

Please:
1. Explain in one sentence what went wrong
2. Provide the fixed test code

Return your response in this exact format:
DIAGNOSIS: <one sentence explanation>
FIXED_CODE:
<fixed python code here>"""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )

        response = message.content[0].text
        print("✅ Agent: Fix generated successfully!")
        return response

    # ----------------------------------------------------------
    # 4. ANALYSE PAGE AND GENERATE FULL TEST SUITE
    # ----------------------------------------------------------
    # The main entry point — give it a URL description and
    # it does everything automatically.
    # ----------------------------------------------------------

    def analyse_and_generate(self, output_file: str = "../tests/test_ai_generated.py"):

        """
        Full pipeline: generate test data + test cases, save to file.

        Args:
            output_file: Where to save the generated tests
        """
        page_description = """
        Login page at: https://practicetestautomation.com/practice-test-login/

        Elements on the page:
        - Username input field (label: "Username")
        - Password input field (label: "Password")
        - Submit button (text: "Submit")

        Valid credentials:
        - Username: student
        - Password: Password123

        After successful login:
        - Page shows heading "Logged In Successfully"
        - A "Log out" link appears

        After failed login:
        - An error message appears with id="error"
        - Invalid username shows: "Your username is invalid!"
        - Invalid password shows: "Your password is invalid!"
        """

        # Step 1: Generate test data
        test_data = self.generate_test_data()

        # Step 2: Generate test cases
        test_code = self.generate_tests(page_description)

        # Step 3: Save to file
        with open(output_file, "w") as f:
            f.write(test_code)

        print(f"\n✅ Agent: Tests saved to {output_file}")
        print(f"📊 Test data generated: {len(test_data['invalid_passwords'])} invalid passwords, "
              f"{len(test_data['invalid_usernames'])} invalid usernames")

        return test_code, test_data
