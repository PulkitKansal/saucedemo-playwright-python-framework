import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import expect, sync_playwright

load_dotenv()


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chromium", choices=["chromium", "firefox", "webkit"])
    parser.addoption("--headed", action="store_true", default=False, help="Run with a visible browser")
    parser.addoption("--base-url", action="store", default=os.getenv("BASE_URL", "https://www.saucedemo.com"))


@pytest.fixture(scope="session")
def settings(request):
    return {
        "base_url": request.config.getoption("--base-url").rstrip("/"),
        "password": os.getenv("PASSWORD", "secret_sauce"),
        "browser": request.config.getoption("--browser"),
    }


@pytest.fixture
def page(request, settings):
    with sync_playwright() as p:
        browser_type = getattr(p, settings["browser"])
        browser = browser_type.launch(headless=not request.config.getoption("--headed"))
        context = browser.new_context(viewport={"width": 1440, "height": 1000})
        page = context.new_page()
        expect.set_options(timeout=15000)
        page.set_default_timeout(15000)
        page.set_default_navigation_timeout(30000)
        yield page
        context.close()
        browser.close()


@pytest.fixture
def app(page, settings):
    from pages.app import SauceDemo
    return SauceDemo(page, settings["base_url"], settings["password"])


@pytest.fixture
def logged_in(app):
    app.login("standard_user")
    app.inventory.expect_loaded()
    return app
