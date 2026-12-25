import pytest

EXPECTED_PRODUCTS = [
    "Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket", "Sauce Labs Onesie", "Test.allTheThings() T-Shirt (Red)"
]

@pytest.mark.inventory
@pytest.mark.smoke
def test_inventory_contains_six_products(logged_in):
    assert logged_in.inventory.products().count() == 6
    assert set(logged_in.inventory.names()) == set(EXPECTED_PRODUCTS)

@pytest.mark.inventory
@pytest.mark.parametrize("sort_option,reverse", [("az", False), ("za", True)])
def test_sort_products_by_name(logged_in, sort_option, reverse):
    logged_in.inventory.sort(sort_option)
    names = logged_in.inventory.names()
    assert names == sorted(names, reverse=reverse)

@pytest.mark.inventory
@pytest.mark.parametrize("sort_option,reverse", [("lohi", False), ("hilo", True)])
def test_sort_products_by_price(logged_in, sort_option, reverse):
    logged_in.inventory.sort(sort_option)
    prices = logged_in.inventory.prices()
    assert prices == sorted(prices, reverse=reverse)

@pytest.mark.inventory
def test_product_detail_shows_name_description_price_and_image(logged_in):
    logged_in.inventory.open_product("Sauce Labs Backpack")
    assert logged_in.page.locator(".inventory_details_name").inner_text() == "Sauce Labs Backpack"
    assert logged_in.page.locator(".inventory_details_desc").is_visible()
    assert logged_in.page.locator(".inventory_details_price").is_visible()
    assert logged_in.page.locator(".inventory_details_img").is_visible()

@pytest.mark.inventory
@pytest.mark.parametrize("product", EXPECTED_PRODUCTS)
def test_each_product_detail_can_be_opened_and_closed(logged_in, product):
    logged_in.inventory.open_product(product)
    assert logged_in.page.locator(".inventory_details_name").inner_text() == product
    logged_in.inventory.back_to_products()

@pytest.mark.inventory
def test_inventory_cart_badge_starts_empty(logged_in):
    assert logged_in.page.locator(".shopping_cart_badge").count() == 0

@pytest.mark.inventory
def test_add_to_cart_button_changes_to_remove(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    assert logged_in.page.locator('[data-test="remove-sauce-labs-backpack"]').is_visible()

@pytest.mark.inventory
def test_product_can_be_added_from_detail_page(logged_in):
    logged_in.inventory.open_product("Sauce Labs Bike Light")
    logged_in.inventory.add_from_detail("sauce-labs-bike-light")
    assert logged_in.page.locator(".shopping_cart_badge").inner_text() == "1"
