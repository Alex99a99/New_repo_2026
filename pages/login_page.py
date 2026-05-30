from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "TODO: add login page URL"

    # Locators
    USERNAME_INPUT = "TODO: add selector"
    PASSWORD_INPUT = "TODO: add selector"
    LOGIN_BUTTON = "TODO: add selector"
    ERROR_MESSAGE = "TODO: add selector"

    def enter_username(self, username):
        self.page.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.page.fill(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.page.click(self.LOGIN_BUTTON)

    def is_on_devices_page(self):
        # TODO: update with actual devices page URL or element check
        return "devices" in self.page.url