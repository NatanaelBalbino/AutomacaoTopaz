
from src.config.settings import REGISTER_URL
from src.locators.register_locators import RegisterLocators
from src.pages.base_page import BasePage


class RegisterPage(BasePage):

    def open_page(self) -> None:
        self.open(REGISTER_URL)

    def fill_field(self, field_name: str, value: str) -> None:
        if field_name not in RegisterLocators.FIELD_LOCATORS:
            raise ValueError(f"Campo desconhecido: {field_name}")
        self.type_text(RegisterLocators.FIELD_LOCATORS[field_name], value)

    def fill_form(self, data: dict[str, str]) -> None:
        for field_name, value in data.items():
            self.fill_field(field_name, value)

    def get_field_value(self, field_name: str) -> str:
        if field_name not in RegisterLocators.FIELD_LOCATORS:
            raise ValueError(f"Campo desconhecido: {field_name}")
        return self.get_value(RegisterLocators.FIELD_LOCATORS[field_name])

    def submit(self) -> None:
        self.click_and_wait_navigation(RegisterLocators.REGISTER_BUTTON)

    def get_error_messages(self) -> list[str]:
        elements = self.find_all_visible(RegisterLocators.ERROR_SPANS)
        return [el.text.strip() for el in elements if el.text.strip()]

    def get_welcome_heading(self) -> str:
        return self.get_text(RegisterLocators.RIGHT_PANEL_TITLE).strip()

    def get_success_message(self) -> str:
        return self.get_text(RegisterLocators.RIGHT_PANEL_MESSAGE).strip()

    def get_left_menu_welcome(self) -> str:
        return self.get_text(RegisterLocators.LEFT_PANEL_WELCOME).strip()

    def is_logged_in(self) -> bool:
        return self.is_visible(RegisterLocators.LOGOUT_LINK, timeout=3)

    def logout_if_logged_in(self) -> None:
        if self.is_logged_in():
            self.click(RegisterLocators.LOGOUT_LINK)

    def go_to_update_contact_info(self) -> None:
        self.click(RegisterLocators.UPDATE_CONTACT_LINK)
