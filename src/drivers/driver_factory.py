"""Factory de WebDriver para alternar entre Chrome, Firefox e Edge."""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from src.config.settings import DEFAULT_BROWSER, HEADLESS, SUPPORTED_BROWSERS


def _configure_chromium_options(options, use_headless: bool) -> None:
    """Aplica flags comuns para navegadores baseados em Chromium (Chrome e Edge)."""
    if use_headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")


def reset_window_size(driver, headless: bool | None = None) -> None:
    """Ajusta ou restaura a janela para 1920x1080 (headless) ou maximizada."""
    use_headless = HEADLESS if headless is None else headless
    if use_headless:
        driver.set_window_size(1920, 1080)
    else:
        driver.maximize_window()


def create_driver(browser_name: str | None = None, headless: bool | None = None):
    """Cria e configura uma instância do Selenium WebDriver.

    O Selenium Manager gerencia automaticamente
    os binários de ChromeDriver, GeckoDriver e EdgeDriver.
    """
    browser = (browser_name or DEFAULT_BROWSER).strip().lower()
    use_headless = HEADLESS if headless is None else headless

    match browser:
        case "chrome":
            options = ChromeOptions()
            _configure_chromium_options(options, use_headless)
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            return webdriver.Chrome(options=options)
        case "firefox":
            options = FirefoxOptions()
            if use_headless:
                options.add_argument("-headless")
            driver = webdriver.Firefox(options=options)
            reset_window_size(driver, use_headless)
            return driver
        case "edge":
            options = EdgeOptions()
            _configure_chromium_options(options, use_headless)
            return webdriver.Edge(options=options)
        case _:
            raise ValueError(
                f"Browser '{browser}' não suportado. Opções válidas: {', '.join(SUPPORTED_BROWSERS)}."
            )
