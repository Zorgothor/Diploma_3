import allure
import pytest
import requests
from selenium import webdriver
from uuid import uuid4

from config import API_URL, HEADLESS
from pages.login_page import LoginPage


def _create_user() -> dict:
    user = {
        "email": f"qa_ui_{uuid4().hex[:10]}@example.com",
        "password": "password123",
        "name": "QA UI",
    }
    response = requests.post(
        f"{API_URL}/auth/register",
        json=user,
        timeout=30,
    )
    response.raise_for_status()
    user["access_token"] = response.json()["accessToken"]
    return user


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
    user = _create_user()
    yield user
    requests.delete(
        f"{API_URL}/auth/user",
        headers={"Authorization": user["access_token"]},
        timeout=30,
    )


@pytest.fixture
def authorized_driver(driver, api_user):
    LoginPage(driver).login(api_user["email"], api_user["password"])
    yield driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    driver = item.funcargs.get("driver") or item.funcargs.get(
        "authorized_driver"
    )
    if driver is None:
        return

    try:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="Screenshot on failure",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        pass
