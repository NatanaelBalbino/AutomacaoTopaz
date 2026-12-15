
from selenium.webdriver.common.by import By


class UpdateContactLocators:
    """Locators da página de Atualização de Contato do ParaBank (updatecontact.htm)."""

    CONTACT_LOCATORS = {
        "First Name": (By.ID, "customer.firstName"),
        "Last Name": (By.ID, "customer.lastName"),
        "Address": (By.ID, "customer.address.street"),
        "City": (By.ID, "customer.address.city"),
        "State": (By.ID, "customer.address.state"),
        "Zip Code": (By.ID, "customer.address.zipCode"),
        "Phone #": (By.ID, "customer.phoneNumber"),
    }
