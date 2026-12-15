
from selenium.webdriver.common.by import By


class OverviewLocators:
    """Locators da página Accounts Overview do ParaBank (overview.htm)."""

    ACCOUNT_TABLE = (By.ID, "accountTable")
    ACCOUNT_ROWS = (By.CSS_SELECTOR, "#accountTable tbody tr")
    ERROR_CONTAINER = (By.ID, "showError")
    ERROR_TITLE = (By.CSS_SELECTOR, "#showError h1.title")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "#showError p.error")
