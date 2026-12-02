from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = "[data-test='inventory-item']"
    ITEM_NAMES = "[data-test='inventory-item-name']"
    CHECKOUT_BTN = "[data-test='checkout']"
    CONTINUE_SHOPPING_BTN = "[data-test='continue-shopping']"

    def get_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    def get_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def remove_item_by_name(self, product_name: str):
        item = self.page.locator(self.CART_ITEMS).filter(has_text=product_name)
        item.locator("button").click()

    def click_checkout(self):
        self.click(self.CHECKOUT_BTN)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)