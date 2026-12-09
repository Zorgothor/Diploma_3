import allure
from selenium.webdriver.common.by import By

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

    @allure.step("Открыть ленту заказов")
    def open(self) -> None:
        super().open(self.PATH)
        self.wait_until_visible(self.HEADING)

    @allure.step("Проверить, что лента заказов открыта")
    def is_opened(self) -> bool:
        return self.is_visible(self.HEADING)

    @staticmethod
    @allure.step("Разобрать число")
    def _parse_number(text: str) -> int:
        digits = "".join(char for char in text if char.isdigit())
        if not digits:
            raise ValueError(f"Не удалось прочитать число из {text!r}")
        return int(digits)

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_orders(self) -> int:
        return self._parse_number(self.text(self.TOTAL_ORDERS_COUNTER))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_orders(self) -> int:
        return self._parse_number(self.text(self.TODAY_ORDERS_COUNTER))

    @allure.step("Получить номера заказов в работе")
    def get_in_progress_numbers(self) -> list[int]:
        numbers = []
        for item in self.find_all(self.IN_PROGRESS_ORDERS):
            text = item.text.strip()
            if text.isdigit():
                numbers.append(int(text))
        return numbers

    @allure.step("Дождаться увеличения счётчика «Выполнено за всё время»")
    def wait_for_total_orders_greater_than(
        self, value: int, timeout: int = 15
    ) -> None:
        self.wait_for(
            lambda _driver: self.get_total_orders() > value,
            timeout=timeout,
        )

    @allure.step("Дождаться увеличения счётчика «Выполнено за сегодня»")
    def wait_for_today_orders_greater_than(
        self, value: int, timeout: int = 15
    ) -> None:
        self.wait_for(
            lambda _driver: self.get_today_orders() > value,
            timeout=timeout,
        )

    @allure.step("Дождаться появления заказа в разделе «В работе»")
    def wait_for_order_in_progress(
        self, number: int, timeout: int = 12
    ) -> bool:
        return self.wait_for(
            lambda _driver: number in self.get_in_progress_numbers(),
            timeout=timeout,
        )
