from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    USERNAME = "[data-test='username']"
    PASSWORD = "[data-test='password']"
    LOGIN_BTN = "[data-test='login-button']"
    ERROR_MSG = "[data-test='error']"

    def open(self):
        self.navigate(BASE_URL)

    def login(self, username: str, password: str):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_error(self) -> str:
        return self.get_text(self.ERROR_MSG)