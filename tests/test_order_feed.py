import allure

from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.story("Счётчики заказов")
    @allure.title(
        "Счётчик «Выполнено за всё время» увеличивается после создания заказа"
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_total_orders_counter_increases(self, authorized_driver):
        feed = FeedPage(authorized_driver)
        feed.open()
        total_before = feed.get_total_orders()

        constructor = ConstructorPage(authorized_driver)
        constructor.open()
        number = constructor.create_order()
        assert number > 0

        feed.open()
        feed.wait_for_total_orders_greater_than(total_before)

        assert feed.get_total_orders() > total_before

    @allure.story("Счётчики заказов")
    @allure.title(
        "Счётчик «Выполнено за сегодня» увеличивается после создания заказа"
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_today_orders_counter_increases(self, authorized_driver):
        feed = FeedPage(authorized_driver)
        feed.open()
        today_before = feed.get_today_orders()

        constructor = ConstructorPage(authorized_driver)
        constructor.open()
        number = constructor.create_order()
        assert number > 0

        feed.open()
        feed.wait_for_today_orders_greater_than(today_before)

        assert feed.get_today_orders() > today_before

    @allure.story("Заказы в работе")
    @allure.title("После оформления заказа его номер появляется в «В работе»")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_order_number_appears_in_progress(self, authorized_driver):
        constructor = ConstructorPage(authorized_driver)
        constructor.open()
        number = constructor.create_order()
        assert number > 0

        feed = FeedPage(authorized_driver)
        feed.open()
        assert feed.wait_for_order_in_progress(number, timeout=12)
        assert number in feed.get_in_progress_numbers()
