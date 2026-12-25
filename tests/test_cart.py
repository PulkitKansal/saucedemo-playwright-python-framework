import pytest

@pytest.mark.cart
@pytest.mark.smoke
def test_add_single_item_and_verify_cart(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "1"
    logged_in.cart.open()
    assert logged_in.cart.items().count() == 1
    assert logged_in.cart.names() == ["Sauce Labs Backpack"]

@pytest.mark.cart
def test_add_multiple_different_items(logged_in):
    for slug in ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-onesie"]:
        logged_in.inventory.add(slug)
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "3"
    logged_in.cart.open()
    assert logged_in.cart.items().count() == 3

@pytest.mark.cart
def test_remove_item_from_inventory(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    logged_in.inventory.remove("sauce-labs-backpack")
    assert logged_in.page.locator(".shopping_cart_badge").count() == 0

@pytest.mark.cart
def test_remove_item_from_cart(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    logged_in.cart.open()
    logged_in.page.locator('[data-test="remove-sauce-labs-backpack"]').click()
    assert logged_in.cart.items().count() == 0

@pytest.mark.cart
def test_cart_badge_updates_after_each_add_and_remove(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "1"
    logged_in.inventory.add("sauce-labs-bike-light")
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "2"
    logged_in.inventory.remove("sauce-labs-backpack")
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "1"

@pytest.mark.cart
def test_continue_shopping_returns_to_inventory(logged_in):
    logged_in.cart.open()
    logged_in.page.locator('[data-test="continue-shopping"]').click()
    assert logged_in.page.url.endswith("inventory.html")

@pytest.mark.cart
def test_cart_remains_available_when_navigating_between_pages(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    logged_in.cart.open()
    logged_in.page.locator('[data-test="continue-shopping"]').click()
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "1"

@pytest.mark.cart
@pytest.mark.edge
def test_checkout_button_from_empty_cart_opens_checkout(logged_in):
    logged_in.cart.open()
    logged_in.page.locator('[data-test="checkout"]').click()
    assert logged_in.page.url.endswith("checkout-step-one.html")
