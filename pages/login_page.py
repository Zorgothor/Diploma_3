import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/login"

    EMAIL_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Email']/following-sibling::input",
    )
    PASSWORD_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Пароль']/following-sibling::input",
    )
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")

    def open(self) -> None:
        super().open(self.PATH)

    @allure.step("Авторизация пользователя {email}")
    def login(self, email: str, password: str) -> None:
        self.open()

        email_input = self.find_visible(self.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(email)

        password_input = self.find_visible(self.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)

        self.click(self.SUBMIT_BUTTON)
        self.wait_for(EC.visibility_of_element_located(self.ORDER_BUTTON))
