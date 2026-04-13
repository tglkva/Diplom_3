from pages.base_page import BasePage
from all_locators.constructor_page_locators import ConstructorPageLocators as CPL
from selenium.webdriver.common.action_chains import ActionChains
import allure


class ConstructorPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = CPL

    @allure.step("Открываем страницу конструктора")
    def open_constructor_page(self):
        self.open(CPL.CONSTRUCTOR_PAGE_URL)
        self.wait_for_element_visible(CPL.COLLECT_BURGER_TEXT)

    @allure.step('Нажимаем на кнопку Конструктор')
    def click_constructor_button(self):
        element = self.wait_for_clickable(CPL.CONSTRUCTOR_BUTTON, timeout=15)
        self.click(element)
    @allure.step('Нажимаем на кнопку Список заказов')
    def click_order_feed_button(self):
        element = self.wait_for_clickable(CPL.ORDER_FEED_BUTTON, timeout=15)
        self.click(element)

    @allure.step('Ожидаем появление текста Детали ингредиентов')
    def wait_for_visability_of_ingredient_details_text(self):
        element =  self.wait_for_clickable(CPL.INGREDIENT_DETAILS_TEXT)

    
        




        