
import os


REGISTER_URL = os.getenv(
    "PARABANK_REGISTER_URL",
    "https://parabank.parasoft.com/parabank/register.htm",
)
HOME_URL = os.getenv(
    "PARABANK_HOME_URL",
    "https://parabank.parasoft.com/parabank/index.htm",
)
TRANSFER_URL = os.getenv(
    "PARABANK_TRANSFER_URL",
    "https://parabank.parasoft.com/parabank/transfer.htm",
)
OVERVIEW_URL = os.getenv(
    "PARABANK_OVERVIEW_URL",
    "https://parabank.parasoft.com/parabank/overview.htm",
)
OPEN_ACCOUNT_URL = os.getenv(
    "PARABANK_OPEN_ACCOUNT_URL",
    "https://parabank.parasoft.com/parabank/openaccount.htm",
)
SUPPORTED_BROWSERS = ("chrome", "firefox", "edge")
DEFAULT_BROWSER = os.getenv("BROWSER", "chrome").strip().lower()
HEADLESS = os.getenv("HEADLESS", "false").strip().lower() in ("1", "true", "yes", "sim")
GENERATE_REPORTS = os.getenv("GENERATE_REPORTS", "false").strip().lower() in ("1", "true", "yes", "sim")
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "15"))
