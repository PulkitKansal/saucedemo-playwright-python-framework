class BasePage:
    def __init__(self, page):
        self.page = page

    def by_test(self, name):
        return self.page.locator(f'[data-test="{name}"]')
