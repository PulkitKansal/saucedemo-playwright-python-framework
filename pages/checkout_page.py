from pages.base_page import BasePage
from playwright.sync_api import expect

class CheckoutPage(BasePage):
    def start(self):
        self.page.locator('[data-test="checkout"]').click()
        self.page.wait_for_url("**/checkout-step-one.html")

    def fill_customer(self, first="Pulkit", last="Tester", postal="160001"):
        self.page.locator('[data-test="firstName"]').fill(first)
        self.page.locator('[data-test="lastName"]').fill(last)
        self.page.locator('[data-test="postalCode"]').fill(postal)

    def continue_to_summary(self):
        self.page.locator('[data-test="continue"]').click()
        self.page.wait_for_url("**/checkout-step-two.html")
        expect(self.summary_items().first).to_be_visible()

    def summary_items(self):
        return self.page.locator('[data-test="inventory-item"]')

    def finish(self):
        self.page.locator('[data-test="finish"]').click()
        self.page.wait_for_url("**/checkout-complete.html")
