import allure
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    ElementNotInteractableException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL, DEFAULT_TIMEOUT
from utils.drag_and_drop import drag_and_drop as perform_drag_and_drop


class BasePage:
    """Базовые действия и элементы, общие для всех страниц."""

    CONSTRUCTOR_LINK = (By.XPATH, "//a[normalize-space()='Конструктор']")
    ORDER_FEED_LINK = (By.XPATH, "//a[normalize-space()='Лента Заказов']")
    ACCOUNT_LINK = (By.XPATH, "//a[normalize-space()='Личный Кабинет']")

    def __init__(
        self,
        driver,
        base_url: str = BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    @allure.step("Открыть страницу")
    def open(self, path: str = "") -> None:
        self.driver.get(f"{self.base_url}{path}")

    @allure.step("Дождаться выполнения условия")
    def wait_for(self, condition, timeout: int | None = None):
        return WebDriverWait(
            self.driver,
            timeout if timeout is not None else self.timeout,
        ).until(condition)

    @allure.step("Найти элемент")
    def find(self, locator):
        return self.wait_for(EC.presence_of_element_located(locator))

    @allure.step("Найти видимый элемент")
    def find_visible(self, locator):
        return self.wait_for(EC.visibility_of_element_located(locator))

    @allure.step("Найти все элементы")
    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Кликнуть по элементу")
    def click(self, locator) -> None:
        element = self.find_visible(locator)
        try:
            element.click()
        except (
            ElementClickInterceptedException,
            ElementNotInteractableException,
            StaleElementReferenceException,
        ):
            # Firefox на стенде иногда перекрывает кнопки невидимым оверлеем.
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента")
    def text(self, locator) -> str:
        return self.find_visible(locator).text.strip()

    @allure.step("Проверить видимость элемента")
    def is_visible(self, locator, timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Дождаться видимости элемента")
    def wait_until_visible(self, locator):
        return self.wait_for(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться исчезновения элемента")
    def wait_until_invisible(self, locator):
        return self.wait_for(EC.invisibility_of_element_located(locator))

    @allure.step("Дождаться URL")
    def wait_url(self, path: str) -> None:
        self.wait_for(EC.url_to_be(f"{self.base_url}{path}"))

    @allure.step("Получить текущий URL")
    def get_current_url(self) -> str:
        return self.driver.current_url

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, source, target) -> None:
        perform_drag_and_drop(self.driver, source, target)

    @allure.step("Переход в раздел «Конструктор»")
    def click_constructor(self) -> None:
        self.click(self.CONSTRUCTOR_LINK)

    @allure.step("Переход в раздел «Лента Заказов»")
    def click_order_feed(self) -> None:
        self.click(self.ORDER_FEED_LINK)
