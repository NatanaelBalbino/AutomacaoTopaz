
from selenium.webdriver.common.by import By


class RegisterLocators:
    """Locators da página Register do ParaBank (register.htm)."""
    FIELD_LOCATORS = {
        "First Name": (By.ID, "customer.firstName"),
        "Last Name": (By.ID, "customer.lastName"),
        "Address": (By.ID, "customer.address.street"),
        "City": (By.ID, "customer.address.city"),
        "State": (By.ID, "customer.address.state"),
        "Zip Code": (By.ID, "customer.address.zipCode"),
        "Phone #": (By.ID, "customer.phoneNumber"),
        "SSN": (By.ID, "customer.ssn"),
        "Username": (By.ID, "customer.username"),
        "Password": (By.ID, "customer.password"),
        "Confirm": (By.ID, "repeatedPassword"),
    }

    REGISTER_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Register']")
    ERROR_SPANS = (By.CSS_SELECTOR, "span.error")
    RIGHT_PANEL_TITLE = (By.CSS_SELECTOR, "#rightPanel h1.title")
    RIGHT_PANEL_MESSAGE = (By.CSS_SELECTOR, "#rightPanel p")
    LEFT_PANEL_WELCOME = (By.CSS_SELECTOR, "#leftPanel p.smallText")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href*='logout.htm']")
    UPDATE_CONTACT_LINK = (By.CSS_SELECTOR, "a[href*='updateprofile.htm']")
