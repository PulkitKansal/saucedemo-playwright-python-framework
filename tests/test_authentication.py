import pytest

USERS = ["standard_user", "problem_user", "performance_glitch_user", "error_user", "visual_user"]

@pytest.mark.auth
@pytest.mark.smoke
@pytest.mark.parametrize("username", USERS)
def test_valid_demo_personas_can_login(app, username):
    app.login(username)

    timeout = 30000 if username == "performance_glitch_user" else 10000

    app.inventory.expect_loaded(timeout=timeout)

@pytest.mark.auth
@pytest.mark.persona
def test_locked_out_user_is_rejected(app):
    app.login("locked_out_user")
    assert "locked out" in app.login_page.error_text().lower()
    assert app.page.url.endswith("/")

@pytest.mark.auth
@pytest.mark.edge
@pytest.mark.parametrize("username,password", [
    ("invalid_user", "secret_sauce"),
    ("standard_user", "wrong_password"),
    ("", "secret_sauce"),
    ("standard_user", ""),
    ("", ""),
    ("unknown", "unknown"),
])
def test_invalid_login_inputs_show_error(app, username, password):
    app.login(username, password)
    assert app.page.locator('[data-test="error"]').is_visible()
    assert app.page.url.endswith("/")

@pytest.mark.auth
@pytest.mark.edge
def test_login_error_can_be_dismissed(app):
    app.login("", "secret_sauce")
    app.page.locator('[data-test="error-button"]').click()
    assert app.page.locator('[data-test="error"]').count() == 0

@pytest.mark.auth
def test_password_field_masks_input(app):
    app.login_page.open(app.base_url)
    assert app.page.locator('[data-test="password"]').get_attribute("type") == "password"

@pytest.mark.auth
def test_login_page_has_expected_controls(app):
    app.login_page.open(app.base_url)
    assert app.page.locator('[data-test="username"]').is_visible()
    assert app.page.locator('[data-test="password"]').is_visible()
    assert app.page.locator('[data-test="login-button"]').is_enabled()
