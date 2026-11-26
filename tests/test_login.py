"""Automated login tests for the Swag Labs demo e-commerce app."""

import re

from playwright.sync_api import Page, expect


def _login(page: Page, username: str, password: str) -> None:
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", username)
    page.fill("#password", password)
    page.click("#login-button")


def test_valid_login_reaches_inventory(page: Page):
    """A valid user should land on the inventory page."""
    _login(page, "standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator(".inventory_list")).to_be_visible()


def test_wrong_password_shows_error(page: Page):
    """A wrong password should show an error and keep the user on the login page."""
    _login(page, "standard_user", "wrong_password")
    error = page.locator('[data-test="error"]')
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")
    expect(page).to_have_url("https://www.saucedemo.com/")


def test_locked_out_user_is_blocked(page: Page):
    """A locked-out account should be rejected with a specific message."""
    _login(page, "locked_out_user", "secret_sauce")
    expect(page.locator('[data-test="error"]')).to_contain_text("locked out")


def test_empty_credentials_show_error(page: Page):
    """Submitting empty fields should show a validation error."""
    page.goto("https://www.saucedemo.com")
    page.click("#login-button")
    expect(page.locator('[data-test="error"]')).to_contain_text("Username is required")


def test_successful_logout_returns_to_login(page: Page):
    """Logout should return the user to the login page."""
    _login(page, "standard_user", "secret_sauce")
    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator("#login-button")).to_be_visible()


def test_products_can_be_sorted_by_price(page: Page):
    """The inventory can be sorted by price low-to-high."""
    _login(page, "standard_user", "secret_sauce")
    page.select_option(".product_sort_container", "lohi")
    prices = page.locator(".inventory_item_price").all_inner_texts()
    parsed = [float(p.replace("$", "")) for p in prices]
    assert parsed == sorted(parsed)
