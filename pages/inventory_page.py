import re
from playwright.sync_api import expect
from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = "[data-test='title']"
    PRODUCT_ITEMS = "[data-test='inventory-item']"
    PRODUCT_NAMES = "[data-test='inventory-item-name']"
    PRODUCT_PRICES = "[data-test='inventory-item-price']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    CART_LINK = "[data-test='shopping-cart-link']"

    def wait_until_loaded(self):
        expect(self.page.locator(self.TITLE)).to_have_text("Products")

    def get_product_count(self) -> int:
        self.wait_until_loaded()
        return self.page.locator(self.PRODUCT_ITEMS).count()

    def add_to_cart_by_name(self, product_name: str):
        item = self.page.locator(self.PRODUCT_ITEMS).filter(has_text=product_name)
        item.locator("button").click()

    def sort_by(self, option_value: str):
        # values: az, za, lohi, hilo
        self.page.locator(self.SORT_DROPDOWN).select_option(option_value)

    def get_all_prices(self) -> list[float]:
        texts = self.page.locator(self.PRODUCT_PRICES).all_inner_texts()
        return [float(t.replace("$", "")) for t in texts]

    def get_all_names(self) -> list[str]:
        return self.page.locator(self.PRODUCT_NAMES).all_inner_texts()

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        try:
            badge.wait_for(state="visible", timeout=3000)
        except Exception:
            return 0  # badge never appeared, so the cart is empty
        return int(badge.inner_text())

    def open_cart(self):
        self.click(self.CART_LINK)
        expect(self.page).to_have_url(re.compile(r"cart\.html"))