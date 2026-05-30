class BasePage:
    URL = ""
    ERROR_MESSAGE = "TODO: add selector"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)

    def get_error_message(self):
        return self.page.inner_text(self.ERROR_MESSAGE)