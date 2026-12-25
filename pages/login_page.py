from pages.base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    username = '[data-test="username"]'
    password = '[data-test="password"]'
    submit = '[data-test="login-button"]'
    error = '[data-test="error"]'

    def open(self, base_url):
        self.page.goto(base_url)
        expect(self.page.locator(self.submit)).to_be_visible()

    def expect_loaded(self):
        expect(self.page.locator(self.submit)).to_be_visible()

    def login(self, username, password):
        self.page.locator(self.username).fill(username)
        self.page.locator(self.password).fill(password)
        self.page.locator(self.submit).click()

    def error_text(self):
        return self.page.locator(self.error).inner_text()
