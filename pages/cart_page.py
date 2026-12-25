from pages.base_page import BasePage
from playwright.sync_api import expect

class CartPage(BasePage):
    def open(self):
        self.page.locator(".shopping_cart_link").click()
        self.page.wait_for_url("**/cart.html")
        expect(self.page.locator('[data-test="cart-list"]')).to_be_visible()

    def items(self):
        return self.page.locator('[data-test="cart-list"] [data-test="inventory-item"]')

    def names(self):
        return self.page.locator('[data-test="cart-list"] [data-test="inventory-item-name"]').all_text_contents()
