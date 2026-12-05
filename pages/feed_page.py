from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class FeedPage(BasePage):
    PATH = "/feed"

    HEADING = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    TOTAL_ORDERS_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']"
        "/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )
    TODAY_ORDERS_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']"
        "/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )
    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//ul[contains(@class,'OrderFeed_orderListReady')]/li",
    )

    def open(self) -> None:
        super().open(self.PATH)
        self.wait_for(EC.visibility_of_element_located(self.HEADING))

    def is_opened(self) -> bool:
        return self.is_visible(self.HEADING)

    @staticmethod
    def _parse_number(text: str) -> int:
        digits = "".join(char for char in text if char.isdigit())
        if not digits:
            raise ValueError(f"Не удалось прочитать число из {text!r}")
        return int(digits)

    def get_total_orders(self) -> int:
        return self._parse_number(self.text(self.TOTAL_ORDERS_COUNTER))

    def get_today_orders(self) -> int:
        return self._parse_number(self.text(self.TODAY_ORDERS_COUNTER))

    def get_in_progress_numbers(self) -> list[int]:
        numbers = []
        for item in self.find_all(self.IN_PROGRESS_ORDERS):
            text = item.text.strip()
            if text.isdigit():
                numbers.append(int(text))
        return numbers

    def wait_for_total_orders_greater_than(
        self, value: int, timeout: int = 15
    ) -> None:
        self.wait_for(
            lambda _driver: self.get_total_orders() > value,
            timeout=timeout,
        )

    def wait_for_today_orders_greater_than(
        self, value: int, timeout: int = 15
    ) -> None:
        self.wait_for(
            lambda _driver: self.get_today_orders() > value,
            timeout=timeout,
        )

    def wait_for_order_in_progress(
        self, number: int, timeout: int = 12
    ) -> bool:
        return self.wait_for(
            lambda _driver: number in self.get_in_progress_numbers(),
            timeout=timeout,
        )
