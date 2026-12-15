
from decimal import Decimal

from selenium.webdriver.common.by import By

from src.config.settings import OVERVIEW_URL
from src.locators.overview_locators import OverviewLocators
from src.pages.base_page import BasePage


def parse_currency(value: str) -> Decimal:
    """Converte string monetária do ParaBank (ex.: '$415.50', '-$10.00') em Decimal."""
    cleaned = value.strip().replace("$", "").replace(",", "")
    return Decimal(cleaned)


class OverviewPage(BasePage):
    """Encapsula leitura de contas, saldos e detecção de erro em overview.htm."""

    def open_page(self) -> None:
        self.open(OVERVIEW_URL)
        self.wait.until(
            lambda d: len(d.find_elements(*OverviewLocators.ACCOUNT_ROWS)) > 0
            or self.is_visible(OverviewLocators.ERROR_CONTAINER, timeout=1)
        )

    def is_error_displayed(self) -> bool:
        return self.is_visible(OverviewLocators.ERROR_CONTAINER, timeout=2)

    def get_error_message(self) -> str:
        return self.get_text(OverviewLocators.ERROR_MESSAGE).strip()

    def get_balances(self) -> tuple[dict[str, Decimal], Decimal]:
        """Retorna (dicionário {conta_id: saldo}, saldo_total)."""
        rows = self.find_all_visible(OverviewLocators.ACCOUNT_ROWS)
        balances: dict[str, Decimal] = {}
        total = Decimal("0.00")

        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) < 2:
                continue
            first_col = cells[0].text.strip()
            second_col = cells[1].text.strip()
            if first_col.lower() == "total":
                total = parse_currency(second_col)
            elif first_col:
                balances[first_col] = parse_currency(second_col)

        return balances, total
