# ============================================================
# pages/login_page.py — Page Object Model (POM)
# ============================================================
# BEST PRACTICE: The Page Object Model is the #1 pattern in
# UI test automation. The idea is simple:
#
#   Each web page gets its own Python class.
#   The class holds two things:
#     1. Locators  — how to FIND elements on the page
#     2. Actions   — what a user CAN DO on the page
#
# WHY? Your tests never touch raw HTML selectors directly.
# If the page changes (e.g. a button ID changes), you fix it
# in ONE place (here), not in every test file.
# ============================================================

from playwright.sync_api import Page, expect
from config import DEFAULT_TIMEOUT


class LoginPage:
    """Represents the login page and all interactions on it."""

    # ----------------------------------------------------------
    # 1. LOCATORS
    # ----------------------------------------------------------
    # We define selectors as class-level constants so they're
    # easy to find and update. Prefer role-based / label-based
    # selectors over CSS/XPath — they're more resilient to
    # styling changes and closer to how a real user sees the page.
    # ----------------------------------------------------------

    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

        # Input fields
        self.username_input = page.get_by_label("Username")
        self.password_input = page.get_by_label("Password")

        # Submit button
        self.submit_button = page.get_by_role("button", name="Submit")

        # Result elements (shown after attempting login)
        self.error_message = page.locator("#error")
        self.success_heading = page.get_by_role("heading", name="Logged In Successfully")
        self.logout_button = page.get_by_role("link", name="Log out")

    # ----------------------------------------------------------
    # 2. ACTIONS
    # ----------------------------------------------------------
    # Each method represents ONE thing the user does.
    # Keep actions small and composable.
    # ----------------------------------------------------------

    def navigate(self):
        """Open the login page in the browser."""
        from config import BASE_URL
        self.page.goto(BASE_URL)

    def enter_username(self, username: str):
        """Type a username into the username field."""
        self.username_input.fill(username)

    def enter_password(self, password: str):
        """Type a password into the password field."""
        self.password_input.fill(password)

    def click_submit(self):
        """Click the Submit button."""
        self.submit_button.click()

    def login(self, username: str, password: str):
        """
        Convenience method: navigate + fill credentials + submit.

        BEST PRACTICE: Provide a high-level 'happy path' action
        so tests can log in in one line without repeating steps.
        """
        self.navigate()
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    # ----------------------------------------------------------
    # 3. ASSERTIONS (optional helpers)
    # ----------------------------------------------------------
    # Putting common assertions here keeps test code clean.
    # Use Playwright's `expect()` — it auto-retries until the
    # condition is true or the timeout expires.
    # ----------------------------------------------------------

    def expect_login_success(self):
        """Assert that the user landed on the success page."""
        expect(self.success_heading).to_be_visible()
        expect(self.logout_button).to_be_visible()

    def expect_error(self, message: str):
        """Assert that a specific error message is shown."""
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(message)
