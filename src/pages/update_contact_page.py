
from selenium.webdriver.support.ui import WebDriverWait

from src.config.settings import DEFAULT_TIMEOUT
from src.locators.update_contact_locators import UpdateContactLocators
from src.pages.base_page import BasePage


class UpdateContactPage(BasePage):
    """Aguarda a tela de Update Contact carregar e retorna os dados do contato."""
    
    def wait_until_loaded(self) -> None:
        first_name_locator = UpdateContactLocators.CONTACT_LOCATORS["First Name"]
        WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(
            lambda d: (d.find_element(*first_name_locator).get_attribute("value") or "") != ""
        )

    def get_contact_data(self) -> dict[str, str]:
        self.wait_until_loaded()
        return {
            field: self.get_value(locator)
            for field, locator in UpdateContactLocators.CONTACT_LOCATORS.items()
        }
