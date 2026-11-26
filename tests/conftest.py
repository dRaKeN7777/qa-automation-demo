import pytest
from playwright.sync_api import sync_playwright


BASE_URL = "https://www.saucedemo.com"


@pytest.fixture(scope="session")
def browser():
    """Launch Chromium once for the whole test session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser):
    """Provide a fresh browser context + page per test for isolation."""
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(10000)
    yield page
    context.close()


@pytest.fixture()
def logged_in_page(page):
    """Navigate to the app and log in as a standard user."""
    page.goto(BASE_URL)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    return page
