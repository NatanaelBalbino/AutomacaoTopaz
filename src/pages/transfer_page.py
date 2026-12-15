
from selenium.webdriver.support.ui import Select

from src.config.settings import TRANSFER_URL
from src.locators.transfer_locators import TransferLocators
from src.pages.base_page import BasePage


class TransferPage(BasePage):
    """Encapsula preenchimento, submissão e leitura de resultado em transfer.htm."""

    def open_page(self) -> None:
        self.open(TRANSFER_URL)
        self.wait.until(
            lambda d: len(Select(d.find_element(*TransferLocators.FROM_ACCOUNT_SELECT)).options) > 0
            or self.is_visible(TransferLocators.ERROR_CONTAINER, timeout=1)
        )

    def get_available_from_accounts(self) -> list[str]:
        select = Select(self.find_visible(TransferLocators.FROM_ACCOUNT_SELECT))
        return [opt.get_attribute("value") or opt.text.strip() for opt in select.options]

    def get_available_to_accounts(self) -> list[str]:
        select = Select(self.find_visible(TransferLocators.TO_ACCOUNT_SELECT))
        return [opt.get_attribute("value") or opt.text.strip() for opt in select.options]

    def transfer(self, amount: str, from_account: str, to_account: str) -> None:
        self.type_text(TransferLocators.AMOUNT_INPUT, amount)
        Select(self.find_visible(TransferLocators.FROM_ACCOUNT_SELECT)).select_by_value(from_account)
        Select(self.find_visible(TransferLocators.TO_ACCOUNT_SELECT)).select_by_value(to_account)
        self.click(TransferLocators.TRANSFER_BUTTON)
        self.wait.until(
            lambda d: self.is_visible(TransferLocators.RESULT_CONTAINER, timeout=1)
            or self.is_visible(TransferLocators.ERROR_CONTAINER, timeout=1)
            or self.is_waf_or_security_block_displayed()
        )

    def is_transfer_complete(self) -> bool:
        return self.is_visible(TransferLocators.RESULT_CONTAINER, timeout=2)

    def get_result_title(self) -> str:
        return self.get_text(TransferLocators.RESULT_TITLE).strip()

    def get_result_message(self) -> str:
        return self.get_text(TransferLocators.RESULT_MESSAGE).strip()

    def is_error_displayed(self) -> bool:
        return self.is_visible(TransferLocators.ERROR_CONTAINER, timeout=2)

    def get_error_title(self) -> str:
        return self.get_text(TransferLocators.ERROR_TITLE).strip()

    def get_error_message(self) -> str:
        return self.get_text(TransferLocators.ERROR_MESSAGE).strip()
