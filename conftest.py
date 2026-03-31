# ============================================================
# conftest.py — Pytest fixtures (shared test setup)
# ============================================================
# BEST PRACTICE: conftest.py is a special pytest file.
# Anything defined here is automatically available to ALL
# tests in the same folder (and subfolders) — no imports needed.
#
# A "fixture" is a reusable piece of setup/teardown logic.
# Instead of copy-pasting browser setup in every test, you
# define it once here and pytest injects it automatically.
# ============================================================

import pytest
from playwright.sync_api import sync_playwright, Browser, Page
from config import BROWSER, HEADLESS, SLOW_MO
from pages.login_page import LoginPage


# ----------------------------------------------------------
# FIXTURE 1: browser
# ----------------------------------------------------------
# scope="session" means ONE browser is launched for the entire
# test run, then closed. This is faster than launching a new
# browser per test.
# ----------------------------------------------------------

@pytest.fixture(scope="session")
def browser():
    """Launch and yield a browser instance for the whole test session."""
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, BROWSER)   # chromium, firefox, or webkit
        browser = browser_type.launch(
            headless=HEADLESS,
            slow_mo=SLOW_MO,
        )
        yield browser
        browser.close()


# ----------------------------------------------------------
# FIXTURE 2: page
# ----------------------------------------------------------
# scope="function" (the default) means a FRESH browser tab
# is created before each test and closed after.
# This gives every test a clean slate — no shared cookies,
# no leftover state from a previous test.
# ----------------------------------------------------------

@pytest.fixture(scope="function")
def page(browser: Browser) -> Page:
    """Open a fresh browser tab for each test, then close it."""
    context = browser.new_context()    # new_context = isolated session (like incognito)
    page = context.new_page()
    yield page
    context.close()                    # closes the tab + clears cookies/storage


# ----------------------------------------------------------
# FIXTURE 3: login_page
# ----------------------------------------------------------
# A higher-level fixture that builds our Page Object on top
# of the raw Playwright `page`. Tests that need to interact
# with the login page just ask for `login_page`.
# ----------------------------------------------------------

@pytest.fixture(scope="function")
def login_page(page: Page) -> LoginPage:
    """Return a LoginPage object wired to the current browser tab."""
    return LoginPage(page)
