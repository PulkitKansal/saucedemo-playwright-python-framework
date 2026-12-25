from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

class SauceDemo:
    def __init__(self, page, base_url, password):
        self.page, self.base_url, self.password = page, base_url, password
        self.login_page = LoginPage(page)
        self.inventory = InventoryPage(page)
        self.cart = CartPage(page)
        self.checkout = CheckoutPage(page)

    def login(self, username="standard_user", password=None):
        self.login_page.open(self.base_url)
        self.login_page.login(username, password if password is not None else self.password)

    def logout(self):
        self.page.locator("#react-burger-menu-btn").click()
        self.page.locator("#logout_sidebar_link").click()
        self.page.wait_for_url("**/")
        self.login_page.expect_loaded()
