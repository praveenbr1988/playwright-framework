import pytest
from playwright.sync_api import Page, expect


class LoginPage:
    """Page Object Model for the Login page."""
    
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://practicetestautomation.com/practice-test-login/"
        
        # Locators
        self.username_input = page.get_by_label("Username")
        self.password_input = page.get_by_label("Password")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.error_message = page.locator("#error")
        self.success_heading = page.get_by_role("heading", name="Logged In Successfully")
        self.logout_link = page.get_by_role("link", name="Log out")
    
    def navigate(self):
        """Navigate to the login page."""
        self.page.goto(self.url)
    
    def login(self, username: str, password: str):
        """Perform login with given credentials."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()
    
    def enter_username(self, username: str):
        """Enter username in the username field."""
        self.username_input.fill(username)
    
    def enter_password(self, password: str):
        """Enter password in the password field."""
        self.password_input.fill(password)
    
    def click_submit(self):
        """Click the submit button."""
        self.submit_button.click()
    
    def expect_login_success(self):
        """Assert that login was successful."""
        expect(self.success_heading).to_be_visible()
        expect(self.logout_link).to_be_visible()
    
    def expect_error(self, message: str):
        """Assert that an error message is displayed."""
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(message)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Fixture that provides a LoginPage instance."""
    return LoginPage(page)


class TestLoginPageDisplay:
    """Tests for login page initial display and elements."""
    
    def test_login_page_loads_correctly(self, login_page: LoginPage):
        """
        Test that the login page loads with all expected elements visible.
        
        Arrange: Navigate to login page
        Act: Check for presence of elements
        Assert: Username, password fields and submit button are visible
        """
        # Arrange
        login_page.navigate()
        
        # Act & Assert
        expect(login_page.username_input).to_be_visible()
        expect(login_page.password_input).to_be_visible()
        expect(login_page.submit_button).to_be_visible()
    
    def test_input_fields_are_empty_initially(self, login_page: LoginPage):
        """
        Test that input fields are empty when page first loads.
        
        Arrange: Navigate to login page
        Act: Check input field values
        Assert: Both fields should be empty
        """
        # Arrange
        login_page.navigate()
        
        # Act & Assert
        expect(login_page.username_input).to_have_value("")
        expect(login_page.password_input).to_have_value("")


class TestSuccessfulLogin:
    """Tests for successful login scenarios."""
    
    def test_login_with_valid_credentials(self, login_page: LoginPage):
        """
        Test successful login with valid username and password.
        
        Arrange: Navigate to login page
        Act: Enter valid credentials and submit
        Assert: Success heading and logout link are displayed
        """
        # Arrange
        login_page.navigate()
        
        # Act
        login_page.login("student", "Password123")
        
        # Assert
        login_page.expect_login_success()
    
    def test_logout_link_is_functional_after_login(self, login_page: LoginPage):
        """
        Test that logout link appears and is clickable after successful login.
        
        Arrange: Navigate to login page and login
        Act: Click logout link
        Assert: User is logged out (redirected away from success page)
        """
        # Arrange
        login_page.navigate()
        login_page.login("student", "Password123")
        
        # Act
        login_page.logout_link.click()
        
        # Assert
        expect(login_page.success_heading).not_to_be_visible()


class TestFailedLogin:
    """Tests for failed login scenarios."""
    
    def test_login_with_invalid_username(self, login_page: LoginPage):
        """
        Test login failure with invalid username.
        
        Arrange: Navigate to login page
        Act: Enter invalid username with valid password and submit
        Assert: Error message about invalid username is displayed
        """
        # Arrange
        login_page.navigate()
        
        # Act
        login_page.login("invaliduser", "Password123")
        
        # Assert
        login_page.expect_error("Your username is invalid!")
    
    def test_login_with_invalid_password(self, login_page: LoginPage):
        """
        Test login failure with valid username but invalid password.
        
        Arrange: Navigate to login page
        Act: Enter valid username with invalid password and submit
        Assert: Error message about invalid password is displayed
        """
        # Arrange
        login_page.navigate()
        
        # Act
        login_page.login("student", "wrongpassword")
        
        # Assert
        login_page.expect_error("Your password is invalid!")
    
    def test_login_with_both_invalid_credentials(self, login_page: LoginPage):
        """