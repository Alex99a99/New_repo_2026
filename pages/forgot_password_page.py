from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    URL = "TODO: add forgot password page URL"

    # Locators
    EMAIL_INPUT = "TODO: add selector"
    SEND_BUTTON = "TODO: add selector"
    BACK_TO_LOGIN_BUTTON = "TODO: add selector"
    CONFIRMATION_MESSAGE = "TODO: add selector"
    ERROR_MESSAGE = "TODO: add selector"

    def enter_email(self, email):
        self.page.fill(self.EMAIL_INPUT, email)

    def click_send(self):
        self.page.click(self.SEND_BUTTON)

    def click_back_to_login(self):
        self.page.click(self.BACK_TO_LOGIN_BUTTON)

    def get_confirmation_message(self):
        return self.page.inner_text(self.CONFIRMATION_MESSAGE)

    def is_on_login_page(self):
        # TODO: update with actual login page URL or element check
        return "login" in self.page.url