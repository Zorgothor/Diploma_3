import allure
import pytest
from selenium import webdriver

from config import HEADLESS
from pages.login_page import LoginPage
from utils.api_users import create_user, delete_user


@pytest.fixture(params=["chrome", "firefox"], ids=["chrome", "firefox"])
def driver(request):
    browser_name = request.param
    allure.dynamic.parameter("browser", browser_name)

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("-headless")
        options.add_argument("--width=1440")
        options.add_argument("--height=1000")
        driver = webdriver.Firefox(options=options)

    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()


@pytest.fixture
def api_user() -> dict:
    user = create_user()
    yield user
    delete_user(user["access_token"])


@pytest.fixture
def authorized_driver(driver, api_user):
    LoginPage(driver).login(api_user["email"], api_user["password"])
    yield driver
