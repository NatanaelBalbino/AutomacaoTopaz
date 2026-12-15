
from selenium.webdriver.support.ui import Select

from src.config.settings import OPEN_ACCOUNT_URL
from src.locators.open_account_locators import OpenAccountLocators
from src.pages.base_page import BasePage


class OpenAccountPage(BasePage):
    """Permite abrir uma nova conta e obter seu identificador."""

    def open_page(self) -> None:
        self.open(OPEN_ACCOUNT_URL)
        self.wait.until(
            lambda d: len(Select(d.find_element(*OpenAccountLocators.FROM_ACCOUNT_SELECT)).options) > 0
        )

    def create_account(self, account_type: str = "CHECKING") -> str:
        Select(self.find_visible(OpenAccountLocators.ACCOUNT_TYPE_SELECT)).select_by_visible_text(
            account_type
        )
        self.click(OpenAccountLocators.OPEN_ACCOUNT_BUTTON)
        self.wait.until(
            lambda d: self.is_visible(OpenAccountLocators.NEW_ACCOUNT_RESULT, timeout=1)
            and self.get_text(OpenAccountLocators.NEW_ACCOUNT_ID_LINK).strip() != ""
        )
        return self.get_text(OpenAccountLocators.NEW_ACCOUNT_ID_LINK).strip()
