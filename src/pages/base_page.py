
from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.config.settings import DEFAULT_TIMEOUT


class BasePage:

    def __init__(self, driver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def find_visible(self, locator: tuple[str, str]):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_present(self, locator: tuple[str, str]):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all_visible(self, locator: tuple[str, str]) -> list:
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def type_text(self, locator: tuple[str, str], text: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        if text != "":
            element.send_keys(text)

    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def click_and_wait_navigation(self, locator: tuple[str, str]) -> None:
        button = self.wait.until(EC.element_to_be_clickable(locator))
        button.click()
        try:
            self.wait.until(EC.staleness_of(button))
        except (StaleElementReferenceException, WebDriverException) as exc:
            if isinstance(exc, WebDriverException) and "does not belong to the document" not in str(exc):
                raise
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.find_visible(locator).text

    def get_value(self, locator: tuple[str, str]) -> str:
        return self.find_visible(locator).get_attribute("value") or ""

    def is_visible(self, locator: tuple[str, str], timeout: int = 2) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @property
    def page_title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    @property
    def page_source(self) -> str:
        return self.driver.page_source

    def is_waf_or_security_block_displayed(self) -> bool:
        """Verifica se a submissão foi bloqueada por WAF/verificação de segurança (ex.: Cloudflare 403)."""
        title_lower = self.page_title.lower()
        source_lower = self.page_source.lower()
        indicators = (
            "just a moment",
            "um momento",
            "verificação de segurança",
            "attention required",
            "cloudflare",
            "403 forbidden",
        )
        return any(token in title_lower or token in source_lower for token in indicators)
