import pytest
import re

@pytest.mark.navigation
def test_menu_contains_all_expected_links(logged_in):
    logged_in.page.locator("#react-burger-menu-btn").click()
    for selector in ["#inventory_sidebar_link", "#about_sidebar_link", "#logout_sidebar_link", "#reset_sidebar_link"]:
        assert logged_in.page.locator(selector).is_visible()

@pytest.mark.navigation
def test_logout_returns_to_login_page(logged_in):
    logged_in.logout()
    assert logged_in.page.locator('[data-test="login-button"]').is_visible()

@pytest.mark.navigation
def test_logout_prevents_back_navigation_to_inventory(logged_in):
    logged_in.logout()
    logged_in.page.go_back()
    assert logged_in.page.locator('[data-test="login-button"]').is_visible()

@pytest.mark.navigation
def test_reset_app_state_clears_cart(logged_in):
    logged_in.inventory.add("sauce-labs-backpack")
    logged_in.page.locator("#react-burger-menu-btn").click()
    logged_in.page.locator("#reset_sidebar_link").click()
    logged_in.page.locator("#react-burger-cross-btn").click()
    assert logged_in.page.locator(".shopping_cart_badge").count() == 0

@pytest.mark.navigation
def test_inventory_sidebar_link_keeps_user_on_inventory(logged_in):
    logged_in.page.locator("#react-burger-menu-btn").click()
    logged_in.page.locator("#inventory_sidebar_link").click()
    assert logged_in.page.url.endswith("inventory.html")

@pytest.mark.navigation
def test_about_link_opens_external_sauce_labs_site(logged_in):
    logged_in.page.locator("#react-burger-menu-btn").click()
    logged_in.page.locator("#about_sidebar_link").click()
    logged_in.page.wait_for_url(
        re.compile(r"https?://(?:www\.)?saucelabs\.com/.*"), wait_until="commit"
    )

@pytest.mark.navigation
@pytest.mark.edge
def test_direct_inventory_url_without_login_redirects_to_login(app):
    app.page.goto(f"{app.base_url}/inventory.html")
    assert app.page.locator('[data-test="login-button"]').is_visible()

@pytest.mark.navigation
@pytest.mark.edge
def test_direct_cart_url_without_login_redirects_to_login(app):
    app.page.goto(f"{app.base_url}/cart.html")
    assert app.page.locator('[data-test="login-button"]').is_visible()
