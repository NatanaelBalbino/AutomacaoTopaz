
from selenium.webdriver.common.by import By


class TransferLocators:
    """Locators da página de Transferência de Fundos do ParaBank (transfer.htm)."""

    AMOUNT_INPUT = (By.ID, "amount")
    FROM_ACCOUNT_SELECT = (By.ID, "fromAccountId")
    TO_ACCOUNT_SELECT = (By.ID, "toAccountId")
    TRANSFER_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Transfer']")

    RESULT_CONTAINER = (By.ID, "showResult")
    RESULT_TITLE = (By.CSS_SELECTOR, "#showResult h1.title")
    RESULT_MESSAGE = (By.CSS_SELECTOR, "#showResult p")

    ERROR_CONTAINER = (By.ID, "showError")
    ERROR_TITLE = (By.CSS_SELECTOR, "#showError h1.title")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "#showError p.error")
