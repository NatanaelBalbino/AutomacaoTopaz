
from src.config.settings import HOME_URL
from src.locators.login_locators import LoginLocators
from src.pages.base_page import BasePage


class LoginPage(BasePage):

    def open_home(self) -> None:
        self.open(HOME_URL)

    def fill_credentials(self, username: str, password: str) -> None:
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        self.type_text(LoginLocators.PASSWORD_INPUT, password)

    def submit_login(self) -> None:
        self.click_and_wait_navigation(LoginLocators.LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        self.fill_credentials(username, password)
        self.submit_login()

    def get_username_value(self) -> str:
        return self.get_value(LoginLocators.USERNAME_INPUT)

    def get_password_value(self) -> str:
        return self.get_value(LoginLocators.PASSWORD_INPUT)

    def get_error_title(self) -> str:
        return self.get_text(LoginLocators.ERROR_TITLE).strip()

    def get_error_message(self) -> str:
        return self.get_text(LoginLocators.ERROR_MESSAGE).strip()

    def get_overview_heading(self) -> str:
        return self.get_text(LoginLocators.OVERVIEW_HEADING).strip()

    def get_left_menu_welcome(self) -> str:
        return self.get_text(LoginLocators.LEFT_PANEL_WELCOME).strip()

    def is_logged_in(self) -> bool:
        return self.is_visible(LoginLocators.LOGOUT_LINK, timeout=3)

    def is_login_form_visible(self) -> bool:
        return self.is_visible(LoginLocators.LOGIN_BUTTON, timeout=3)

    def logout_if_logged_in(self) -> None:
        if self.is_visible(LoginLocators.LOGOUT_LINK, timeout=2):
            self.click(LoginLocators.LOGOUT_LINK)
