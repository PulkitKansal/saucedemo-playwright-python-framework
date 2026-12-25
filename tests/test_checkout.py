import pytest


def add_backpack_and_start_checkout(app):
    app.login("standard_user")
    app.inventory.expect_loaded()
    app.inventory.add("sauce-labs-backpack")
    app.cart.open()
    app.checkout.start()

@pytest.mark.checkout
@pytest.mark.smoke
def test_checkout_happy_path_and_order_confirmation(app):
    add_backpack_and_start_checkout(app)
    app.checkout.fill_customer()
    app.checkout.continue_to_summary()
    assert app.checkout.summary_items().count() == 1
    app.checkout.finish()
    assert app.page.locator(".complete-header").inner_text() == "Thank you for your order!"
    assert app.page.locator(".complete-text").is_visible()

@pytest.mark.checkout
@pytest.mark.parametrize("first,last,postal,error", [
    ("", "Tester", "160001", "First Name is required"),
    ("Pulkit", "", "160001", "Last Name is required"),
    ("Pulkit", "Tester", "", "Postal Code is required"),
    ("", "", "", "First Name is required"),
])
def test_checkout_required_field_validation(app, first, last, postal, error):
    add_backpack_and_start_checkout(app)
    app.checkout.fill_customer(first, last, postal)
    app.page.locator('[data-test="continue"]').click()
    assert error in app.page.locator('[data-test="error"]').inner_text()
    assert app.page.url.endswith("checkout-step-one.html")

@pytest.mark.checkout
@pytest.mark.parametrize("first,last,postal", [
    ("A", "B", "1"),
    ("Pulkit-123", "Tester_456", "160001-ABC"),
    ("李", "测试", "00000"),
    ("A" * 80, "B" * 80, "9" * 20),
])
def test_checkout_accepts_nonempty_customer_values(app, first, last, postal):
    add_backpack_and_start_checkout(app)
    app.checkout.fill_customer(first, last, postal)
    app.checkout.continue_to_summary()
    assert app.page.url.endswith("checkout-step-two.html")

@pytest.mark.checkout
def test_checkout_summary_subtotal_tax_and_total_are_consistent(app):
    app.login("standard_user")
    app.inventory.expect_loaded()
    app.inventory.add("sauce-labs-backpack")
    app.inventory.add("sauce-labs-bike-light")
    app.cart.open()
    app.checkout.start()
    app.checkout.fill_customer()
    app.checkout.continue_to_summary()
    subtotal = float(app.page.locator(".summary_subtotal_label").inner_text().split("$")[1])
    tax = float(app.page.locator(".summary_tax_label").inner_text().split("$")[1])
    total = float(app.page.locator(".summary_total_label").inner_text().split("$")[1])
    item_prices = [float(x.replace("$", "")) for x in app.page.locator(".inventory_item_price").all_text_contents()]
    assert round(sum(item_prices), 2) == subtotal
    assert round(subtotal + tax, 2) == total

@pytest.mark.checkout
def test_cancel_checkout_information_returns_to_cart(app):
    add_backpack_and_start_checkout(app)
    app.page.locator('[data-test="cancel"]').click()
    assert app.page.url.endswith("cart.html")

@pytest.mark.checkout
def test_cancel_checkout_overview_returns_to_inventory(app):
    add_backpack_and_start_checkout(app)
    app.checkout.fill_customer()
    app.checkout.continue_to_summary()
    app.page.locator('[data-test="cancel"]').click()
    assert app.page.url.endswith("inventory.html")

@pytest.mark.checkout
def test_order_confirmation_has_back_home_action(app):
    add_backpack_and_start_checkout(app)
    app.checkout.fill_customer()
    app.checkout.continue_to_summary()
    app.checkout.finish()
    app.page.locator('[data-test="back-to-products"]').click()
    assert app.page.url.endswith("inventory.html")
