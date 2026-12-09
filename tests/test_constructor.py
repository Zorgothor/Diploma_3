import allure

from config import BASE_URL
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Конструктор")
class TestConstructor:
    @allure.story("Навигация")
    @allure.title("Переход в «Конструктор» по клику в шапке")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_constructor_opens_constructor(self, driver):
        feed = FeedPage(driver)
        feed.open()
        assert feed.is_opened()

        feed.click_constructor()

        constructor = ConstructorPage(driver)
        assert constructor.is_opened()
        assert feed.get_current_url().rstrip("/") == BASE_URL

    @allure.story("Навигация")
    @allure.title("Переход в «Лента Заказов» по клику в шапке")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_order_feed_opens_feed(self, driver):
        constructor = ConstructorPage(driver)
        constructor.open()
        assert constructor.is_opened()

        constructor.click_order_feed()

        feed = FeedPage(driver)
        assert feed.is_opened()
        assert constructor.get_current_url().rstrip("/") == f"{BASE_URL}/feed"

    @allure.story("Карточка ингредиента")
    @allure.title("Клик по ингредиенту открывает всплывающее окно с деталями")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ingredient_click_opens_details_modal(self, driver):
        name = "Краторная булка N-200i"
        constructor = ConstructorPage(driver)

        constructor.open()
        assert constructor.is_opened()

        constructor.open_ingredient(name)

        assert constructor.is_ingredient_modal_opened(name)

    @allure.story("Карточка ингредиента")
    @allure.title("Всплывающее окно закрывается кликом по крестику")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ingredient_modal_closes_by_cross(self, driver):
        name = "Краторная булка N-200i"
        constructor = ConstructorPage(driver)

        constructor.open()
        constructor.open_ingredient(name)
        assert constructor.is_ingredient_modal_opened(name)

        constructor.close_modal()

        assert not constructor.is_modal_opened()

    @allure.story("Счётчик ингредиента")
    @allure.title("При добавлении ингредиента его счётчик увеличивается")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_ingredient_increments_counter(self, driver):
        name = "Соус фирменный Space Sauce"
        constructor = ConstructorPage(driver)

        constructor.open()
        assert constructor.is_opened()

        before = constructor.get_ingredient_counter(name)
        after = constructor.add_ingredient(name)

        assert after == before + 1
        assert name in constructor.text(constructor.BASKET)
