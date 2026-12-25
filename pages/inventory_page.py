import re

from playwright.sync_api import expect
from pages.base_page import BasePage

class InventoryPage(BasePage):
    inventory_url = re.compile(r"/inventory\.html(?:\?.*)?$")
    detail_url = re.compile(r"/inventory-item\.html\?id=\d+$")
    inventory_list = ".inventory_list"
    inventory_item = ".inventory_item"
    product_name = ".inventory_item_name"
    product_price = ".inventory_item_price"
    sort_control = '[data-test="product-sort-container"]'

    def expect_loaded(self, timeout=10000):
        expect(self.page).to_have_url(
            self.inventory_url,
            timeout=timeout
        )
        expect(self.page.locator(self.inventory_list)).to_be_visible(
            timeout=timeout
        )
        expect(self.page.locator(self.inventory_item).first).to_be_visible(
            timeout=timeout
        )

    def products(self):
        return self.page.locator(self.inventory_item)

    def names(self):
        return [name.strip() for name in self.page.locator(self.product_name).all_text_contents()]

    def prices(self):
        return [
            float(value.replace("$", "").replace(",", "").strip())
            for value in self.page.locator(self.product_price).all_text_contents()
        ]

    def sort(self, option):
        self.page.locator(self.sort_control).select_option(option)

    def add(self, slug):
        self.by_test(f"add-to-cart-{slug}").click()

    def remove(self, slug):
        self.by_test(f"remove-{slug}").click()

    def open_product(self, name):
        self.page.locator(self.product_name, has_text=name).click()
        expect(self.page).to_have_url(self.detail_url)
        expect(self.page.locator(".inventory_details_name")).to_have_text(name)

    def add_from_detail(self, slug):
        # The inventory grid uses product-specific test ids; the detail page
        # exposes the action as the generic `add-to-cart` control.
        self.by_test("add-to-cart").click()
        expect(self.by_test("remove")).to_be_visible()

    def back_to_products(self):
        self.by_test("back-to-products").click()
        self.expect_loaded()
