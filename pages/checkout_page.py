from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Step one: your information
    FIRST_NAME = "[data-test='firstName']"
    LAST_NAME = "[data-test='lastName']"
    POSTAL_CODE = "[data-test='postalCode']"
    CONTINUE_BTN = "[data-test='continue']"
    ERROR_MSG = "[data-test='error']"

    # Step two: overview
    SUBTOTAL = "[data-test='subtotal-label']"
    TAX = "[data-test='tax-label']"
    TOTAL = "[data-test='total-label']"
    FINISH_BTN = "[data-test='finish']"

    # Step three: complete
    COMPLETE_HEADER = "[data-test='complete-header']"

    def fill_details(self, first: str, last: str, postal: str):
        self.fill(self.FIRST_NAME, first)
        self.fill(self.LAST_NAME, last)
        self.fill(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE_BTN)

    def get_error(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def _money(self, locator: str) -> float:
        # "Item total: $29.99" -> 29.99
        text = self.get_text(locator)
        return float(text.split("$")[1])

    def get_subtotal(self) -> float:
        return self._money(self.SUBTOTAL)

    def get_tax(self) -> float:
        return self._money(self.TAX)

    def get_total(self) -> float:
        return self._money(self.TOTAL)

    def finish_order(self):
        self.click(self.FINISH_BTN)

    def get_confirmation(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)