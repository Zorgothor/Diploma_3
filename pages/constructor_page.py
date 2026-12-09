import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ConstructorPage(BasePage):
    PATH = "/"

    HEADING = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    BASKET = (By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']")
    ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")

    MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened']")
    MODAL_CLOSE = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] "
        "button[class*='Modal_modal__close']",
    )
    MODAL_TITLE_INGREDIENT = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal_opened')]"
        "//h2[normalize-space()='Детали ингредиента']",
    )
    ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal_opened')]"
        "//h2[contains(@class,'Modal_modal__title_shadow')]",
    )
    ORDER_NUMBER_PLACEHOLDER = "9999"

    DEFAULT_BUN = "Краторная булка N-200i"
    DEFAULT_SAUCE = "Соус фирменный Space Sauce"

    @allure.step("Открыть страницу конструктора")
    def open(self) -> None:
        super().open(self.PATH)

    @allure.step("Проверить, что конструктор открыт")
    def is_opened(self) -> bool:
        return self.is_visible(self.HEADING)

    @staticmethod
    @allure.step("Получить локатор ингредиента")
    def ingredient_locator(name: str):
        return (
            By.XPATH,
            f"//a[.//p[normalize-space()='{name}']]",
        )

    @staticmethod
    @allure.step("Получить локатор счётчика ингредиента")
    def ingredient_counter_locator(name: str):
        return (
            By.XPATH,
            f"//a[.//p[normalize-space()='{name}']]"
            "//p[contains(@class,'counter_counter__num')]",
        )

    @allure.step("Получить счётчик ингредиента {name}")
    def get_ingredient_counter(self, name: str) -> int:
        return int(self.text(self.ingredient_counter_locator(name)))

    @allure.step("Получить значение счётчика ингредиента {name}")
    def _counter_value(self, name: str) -> int:
        elements = self.find_all(self.ingredient_counter_locator(name))
        if not elements:
            return -1
        text = elements[0].text.strip()
        return int(text) if text.isdigit() else -1

    @allure.step("Проверить, что модальное окно открыто")
    def is_modal_opened(self) -> bool:
        return self.is_visible(self.MODAL, timeout=2)

    @allure.step("Открыть карточку ингредиента {name}")
    def open_ingredient(self, name: str) -> None:
        self.click(self.ingredient_locator(name))
        self.wait_until_visible(self.MODAL_TITLE_INGREDIENT)

    @allure.step("Проверить модальное окно ингредиента {name}")
    def is_ingredient_modal_opened(self, name: str) -> bool:
        if not self.is_modal_opened():
            return False
        modal = self.find_visible(self.MODAL)
        return (
            "Детали ингредиента" in modal.text
            and name in modal.text
        )

    @allure.step("Закрыть модальное окно")
    def close_modal(self) -> None:
        self.click(self.MODAL_CLOSE)
        self.wait_until_invisible(self.MODAL)

    @allure.step("Добавить ингредиент {name} в заказ")
    def add_ingredient(self, name: str) -> int:
        before = self._counter_value(name)

        source = self.find(self.ingredient_locator(name))
        target = self.find(self.BASKET)
        self.drag_and_drop(source, target)

        self.wait_for(lambda _driver: self._counter_value(name) > before)
        return self._counter_value(name)

    @allure.step("Оформить заказ")
    def create_order(self) -> int:
        self.add_ingredient(self.DEFAULT_BUN)
        self.add_ingredient(self.DEFAULT_SAUCE)

        self.click(self.ORDER_BUTTON)
        number = self.get_order_number()
        self.close_modal()
        return number

    @allure.step("Проверить, что номер заказа загрузился")
    def _is_order_number_ready(self) -> int | bool:
        elements = self.find_all(self.ORDER_NUMBER)
        if not elements:
            return False

        text = elements[0].text.strip()
        if text.isdigit() and text != self.ORDER_NUMBER_PLACEHOLDER:
            return int(text)
        return False

    @allure.step("Получить номер заказа")
    def get_order_number(self) -> int:
        self.wait_until_visible(self.ORDER_NUMBER)
        return self.wait_for(
            lambda _driver: self._is_order_number_ready()
        )
