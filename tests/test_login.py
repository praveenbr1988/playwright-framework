# ============================================================
# tests/test_login.py — Login test cases
# ============================================================
# BEST PRACTICE: Test files live in a 'tests/' folder and
# are named  test_*.py  so pytest discovers them automatically.
#
# Each test function is named  test_*  for the same reason.
#
# STRUCTURE we follow here: AAA pattern
#   Arrange  — set up data / navigate to the page
#   Act      — perform the user action
#   Assert   — check the result
# ============================================================

import pytest
from pages.login_page import LoginPage
from config import VALID_USERNAME, VALID_PASSWORD


class TestLogin:
    """
    Group related tests inside a class.
    BEST PRACTICE: Use classes to organise tests by feature/page.
    The class name describes WHAT is being tested.
    """

    # ----------------------------------------------------------
    # TEST 1: Happy path — valid credentials
    # ----------------------------------------------------------
    def test_successful_login(self, login_page: LoginPage):
        """
        SCENARIO: A registered user logs in with correct credentials.
        EXPECTED: They land on the success page and see a logout button.
        """
        # Arrange + Act  (our login() convenience method does both)
        login_page.login(VALID_USERNAME, VALID_PASSWORD)

        # Assert
        login_page.expect_login_success()

    # ----------------------------------------------------------
    # TEST 2: Wrong password
    # ----------------------------------------------------------
    def test_invalid_password(self, login_page: LoginPage):
        """
        SCENARIO: A user enters a correct username but wrong password.
        EXPECTED: An error message is displayed.
        """
        # Arrange
        login_page.navigate()

        # Act
        login_page.enter_username(VALID_USERNAME)
        login_page.enter_password("WrongPassword!")
        login_page.click_submit()

        # Assert
        login_page.expect_error("Your password is invalid!")

    # ----------------------------------------------------------
    # TEST 3: Wrong username
    # ----------------------------------------------------------
    def test_invalid_username(self, login_page: LoginPage):
        """
        SCENARIO: A user enters an incorrect username.
        EXPECTED: An error message is displayed.
        """
        # Arrange
        login_page.navigate()

        # Act
        login_page.enter_username("not_a_real_user")
        login_page.enter_password(VALID_PASSWORD)
        login_page.click_submit()

        # Assert
        login_page.expect_error("Your username is invalid!")

    # ----------------------------------------------------------
    # TEST 4: Empty credentials (edge case)
    # ----------------------------------------------------------
    def test_empty_credentials(self, login_page: LoginPage):
        """
        SCENARIO: A user clicks Submit without entering anything.
        EXPECTED: An error is shown — the form should not submit silently.
        """
        login_page.navigate()
        login_page.click_submit()
        login_page.expect_error("Your username is invalid!")

    # ----------------------------------------------------------
    # TEST 5: Parametrized — multiple bad passwords in one test
    # ----------------------------------------------------------
    # BEST PRACTICE: Use @pytest.mark.parametrize to run the same
    # test logic with many different inputs. Avoids copy-paste tests.
    # ----------------------------------------------------------

    @pytest.mark.parametrize("bad_password", [
        "wrongpass",
        "PASSWORD123",      # case-sensitive check
        "Password123 ",     # trailing space
        "",                 # empty password
    ])
    def test_multiple_bad_passwords(self, login_page: LoginPage, bad_password: str):
        """
        SCENARIO: Various incorrect passwords are tried.
        EXPECTED: Each one is rejected with an error.
        """
        login_page.navigate()
        login_page.enter_username(VALID_USERNAME)
        login_page.enter_password(bad_password)
        login_page.click_submit()

        # Any bad credential should produce an error message
        login_page.expect_error("invalid")
