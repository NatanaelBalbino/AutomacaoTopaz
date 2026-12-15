
from selenium.webdriver.common.by import By


class OpenAccountLocators:
    """Locators da página Open New Account do ParaBank (openaccount.htm)."""

    ACCOUNT_TYPE_SELECT = (By.ID, "type")
    FROM_ACCOUNT_SELECT = (By.ID, "fromAccountId")
    OPEN_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "input[type='button'][value='Open New Account']")
    NEW_ACCOUNT_RESULT = (By.ID, "openAccountResult")
    NEW_ACCOUNT_ID_LINK = (By.ID, "newAccountId")
