import pytest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from all_locators.constructor_page_locators import ConstructorPageLocators as CPL
from all_locators.order_feed_locators import OrderFeedPageLocators as OFL
import allure
from selenium.webdriver import ActionChains



class TestConstructorPage:

    @allure.title("Переход на страницу Конструктор при клике на кнопку Конструктор")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_transition_by_clicking_constructor_button(self, browser):
        constructor_page = ConstructorPage(browser)
        order_feed_page = OrderFeedPage(browser)
        
        with allure.step("Открываем стартовую страницу"):
            constructor_page.open_constructor_page()
        
        with allure.step("Кликаем на кнопку Лента заказов"):
            constructor_page.click_element_with_wait(OFL.ORDER_FEED_BUTTON)
        
        with allure.step("Ожидаем появления текста ленты заказов"):
            order_feed_page.find(OFL.ORDER_FEED_TEXT)
        
        with allure.step("Кликаем на кнопку Конструктор"):
            order_feed_page.click_element_with_wait(CPL.CONSTRUCTOR_BUTTON)
        
        with allure.step("Ожидаем появления заголовка конструктора"):
            constructor_page.find(CPL.COLLECT_BURGER_TEXT)
        
        with allure.step("Проверяем текст заголовка"):
            assert constructor_page.get_text(CPL.COLLECT_BURGER_TEXT) == "Соберите бургер"
            
    @allure.title("Переход на страницу Лента заказов при клике на кнопку Лента заказов")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_transition_by_clicking_order_feed_button(self, browser):

        constructor_page = ConstructorPage(browser)
        order_feed_page = OrderFeedPage(browser)
        
        with allure.step("Открываем стартовую страницу"):
            constructor_page.open_constructor_page()
        
        with allure.step("Кликаем на кнопку Лента заказов"):
            constructor_page.click_element_with_wait(OFL.ORDER_FEED_BUTTON)
        
        with allure.step("Ожидаем появления текста ленты заказов"):
            order_feed_page.find(OFL.ORDER_FEED_TEXT)
        
        with allure.step("Проверяем текст заголовка"):
            assert order_feed_page.get_text(OFL.ORDER_FEED_TEXT) == "Лента заказов"

    @allure.title("Появление всплывающего окна при нажатии на ингредиент")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_pop_up_window_appereance_click_ingredient(self, browser):

        constructor_page = ConstructorPage(browser)
    
        with allure.step("Открываем страницу конструктора"):
            constructor_page.open_constructor_page()
        
        with allure.step("Открываем всплывающее окно ингредиента"):
            constructor_page.click_element_with_wait(CPL.BUN_R2_D3_IMG)
            
        with allure.step("Ожидаем появления текста Детали ингредиента"): 
            constructor_page.wait_for_visability_of_ingredient_details_text()
        
            assert constructor_page.is_element_visible(CPL.INGREDIENT_DETAILS_TEXT)
            
    @allure.title("Закртытие всплывающего окна при нажатии на крестик")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_pop_up_window_close_click_cross(self, browser):

        constructor_page = ConstructorPage(browser)
    
        with allure.step("Открываем страницу конструктора"):
            constructor_page.open_constructor_page()
        
        with allure.step("Открываем всплывающее окно ингредиента"):
            constructor_page.click_element_with_wait(CPL.BUN_R2_D3_IMG)
            
            constructor_page.wait_for_visability_of_ingredient_details_text()

        with allure.step("Закрываем всплывающее окно"):
            constructor_page.click_element_with_wait(CPL.INGREDIENT_DETAILS_CLOSE_BUTTON)
        
        with allure.step("Проверяем закрытие окна"):
            constructor_page.wait_for_visability_of_ingredient_details_text()

            assert constructor_page.is_element_visible(CPL.COLLECT_BURGER_TEXT)

    @allure.title("При добавлении ингредиента в заказ счетчик ингредиента увеличивается")
    @pytest.mark.parametrize("browser", ['chrome', 'firefox'], indirect=True)
    def test_add_ingredient_to_order_counter_is_increasing(self, browser):

        constructor_page = ConstructorPage(browser)
    
        with allure.step("Открываем страницу конструктора"):
            constructor_page.open_constructor_page()
            
        with allure.step("Проверяем наличие счетчика"):
            counter_element = constructor_page.find(CPL.BUN_R2_D3_IMG_COUNTER)

            initial_count = int(counter_element.text)
            

        with allure.step("Перетаскиваем ингредиент"):
            constructor_page.drag_and_drop_with_wait(
                CPL.BUN_R2_D3_IMG,  
                CPL.MOVE_HERE         
            )
            
        with allure.step("Проверяем увеличение счетчика"):
            updated_counter = constructor_page.find(CPL.BUN_R2_D3_IMG_COUNTER)
            final_count = int(updated_counter.text)
            assert final_count == initial_count + 2







