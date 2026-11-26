"""End-to-end checkout flow test for the Swag Labs demo e-commerce app."""

import re

from playwright.sync_api import Page, expect


def test_complete_checkout_journey(logged_in_page: Page):
    """A user can add an item, check out, and complete an order."""
    page = logged_in_page

    # Add a specific item to the cart.
    page.click('[data-test="add-to-cart-sauce-labs-backpack"]')
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    # Open the cart and verify the item is there.
    page.click(".shopping_cart_link")
    expect(page.locator(".cart_item")).to_have_count(1)

    # Proceed to checkout.
    page.click("#checkout")
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))

    # Fill the checkout form.
    page.fill("#first-name", "Dipesh")
    page.fill("#last-name", "Sah")
    page.fill("#postal-code", "44600")
    page.click("#continue")
    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))

    # Finish the order.
    page.click("#finish")
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")
    expect(page).to_have_url(re.compile(r"/checkout-complete\.html$"))


def test_checkout_requires_shipping_details(logged_in_page: Page):
    """Checkout should not proceed without required shipping fields."""
    page = logged_in_page
    page.click('[data-test="add-to-cart-sauce-labs-backpack"]')
    page.click(".shopping_cart_link")
    page.click("#checkout")

    # Submit with empty fields — should show a validation error.
    page.click("#continue")
    expect(page.locator('[data-test="error"]')).to_contain_text("First Name is required")
    expect(page).to_have_url(re.compile(r"/checkout-step-one\.html$"))
