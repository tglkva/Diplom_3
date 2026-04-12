import pytest
from pages.base_page import BasePage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from all_locators.constructor_page_locators import ConstructorPageLocators as CPL
from all_locators.order_feed_locators import OrderFeedPageLocators as OFL
import allure
from user_methods import *


    
class TestOrderFeedPage:

    @allure.title("Созданный заказ отображается в секции В работе")
    @pytest.mark.usefixture("prepare_test_data")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_new_order_appears_in_the_section_in_work(self, browser, prepare_test_data):

        order_number = prepare_test_data["number"]  
    
        with allure.step("Открываем страницу конструктора"):
            constructor_page = ConstructorPage(browser)
            order_feed_page = OrderFeedPage(browser)
            constructor_page.open_constructor_page()
                
        with allure.step("Нажимаем на кнопку списка заказов"):
            constructor_page.click_element_with_wait(OFL.ORDER_FEED_BUTTON)

        with allure.step("Ожидаем появления текста ленты заказов"):
            order_feed_page.find(OFL.ORDER_FEED_TEXT)

        with allure.step("Прокручиваем до зоны В работе"):  
            order_feed_page.scroll_to_element(OFL.IN_WORK_ZONE)

        with allure.step("Ждем появление номера заказа"): 
            order_feed_page.wait_for_order_number(order_number)

        with allure.step("Проверяем появление заказа в списке"):
            assert order_feed_page.is_order_present_in_list(order_number)
            

    @allure.title("После создания заказа счетчик 'Выполнено за все время' увеличивается")

    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_completed_counter_for_all_time_increase_after_order(
        self, 
        browser  
    ):
        with allure.step("Открываем страницу ленты заказов"):
            constructor_page = ConstructorPage(browser)
            order_feed_page = OrderFeedPage(browser)
            constructor_page.open_constructor_page()
        
        with allure.step("Кликаем на кнопку Лента заказов"):
            constructor_page.click_element_with_wait(OFL.ORDER_FEED_BUTTON)

        with allure.step("Ищем строку Лента заказов"):  
            order_feed_page.find(OFL.ORDER_FEED_TEXT)
        
        with allure.step("Прокручиваем до элемента"):  
            order_feed_page.scroll_to_element(OFL.COMPLETED_FOR_ALL_TIME_NUMBER)
        
        with allure.step("Узнаем данные счетчика"):
            initial_text = order_feed_page.find(OFL.COMPLETED_FOR_ALL_TIME_NUMBER).text
            initial_value = int(''.join(filter(str.isdigit, initial_text)))
    
        with allure.step("Создаем новый заказ"):
            order = create_order()

        with allure.step("Проверяем увеличение счетчика"):
            new_text = order_feed_page.find(OFL.COMPLETED_FOR_ALL_TIME_NUMBER).text
            new_value = int(''.join(filter(str.isdigit, new_text)))

        with allure.step("Проверяем увеличение на ожидаемое значение"):
            assert new_value == initial_value + 1
            

    @allure.title("После создания заказа счетчик 'Выполнено за сегодня' увеличивается")

    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_completed_counter_for_today_increase_after_order(
        self, 
        browser
    ):
        with allure.step("Открываем страницу ленты заказов"):
            constructor_page = ConstructorPage(browser)
            order_feed_page = OrderFeedPage(browser)
            constructor_page.open_constructor_page()
        
        with allure.step("Кликаем на кнопку Лента заказов"):
            constructor_page.click_element_with_wait(OFL.ORDER_FEED_BUTTON)

        with allure.step("Ищем строку Лента заказов"):  
            order_feed_page.find(OFL.ORDER_FEED_TEXT)
        
        with allure.step("Прокручиваем до элемента"):  
            order_feed_page.scroll_to_element(OFL.COMPLETED_FOR_TODAY_NUMBER)
        
        with allure.step("Узнаем данные счетчика"):
            initial_text = order_feed_page.find(OFL.COMPLETED_FOR_TODAY_NUMBER).text
            initial_value = int(''.join(filter(str.isdigit, initial_text)))
    
        with allure.step("Создаем новый заказ"):
            order = create_order()


        with allure.step("Проверяем увеличение счетчика"):
            new_text = order_feed_page.find(OFL.COMPLETED_FOR_TODAY_NUMBER).text
            new_value = int(''.join(filter(str.isdigit, new_text)))

        
        with allure.step("Проверяем увеличение на ожидаемое значение"):
            assert new_value == initial_value + 1          
        
  