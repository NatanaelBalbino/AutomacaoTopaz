
from selenium.webdriver.common.by import By


class LoginLocators:
    """Locators da página inicial do ParaBank (index.htm) referentes a area de login."""
    
    USERNAME_INPUT = (By.CSS_SELECTOR, "#loginPanel input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#loginPanel input[name='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#loginPanel input[type='submit'][value='Log In']")
    ERROR_TITLE = (By.CSS_SELECTOR, "#rightPanel h1.title")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "#rightPanel p.error")
    OVERVIEW_HEADING = (By.CSS_SELECTOR, "#rightPanel h1.title")
    LEFT_PANEL_WELCOME = (By.CSS_SELECTOR, "#leftPanel p.smallText")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href*='logout.htm']")
