from pages.base_page import BasePage
from all_locators.order_feed_locators import OrderFeedPageLocators as OFL
from selenium.webdriver.common.action_chains import ActionChains
from conftest import *
import allure
from selenium.webdriver.common.by import By


class OrderFeedPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver) 
        self.locators = OFL

    @allure.step("Открываем страницу ленты заказов")
    def open_order_feed_page(self):
        self.open(OFL.ORDER_FEED_PAGE)
        self.wait_for_element_visible(OFL.ORDER_FEED_TEXT)

    @allure.step("Проверяем наличие заказа в списке 'В работе'")
    def is_order_present_in_list(self):
        return self.is_element_present(OFL.LIST_IN_WORK)
  
    @allure.step("Прокручиваем до элемента")
    def scroll_to_element(self, locator):
        element = self.find(locator)
        super().scroll_to_element(element)

    @allure.step("Ждем появление номера заказа")
    def wait_for_order_number(self, order_number):
        order_locator = (
            self.locators.ORDER_NUMBER[0],
            self.locators.ORDER_NUMBER[1].format(order_number=order_number)  
        )  
        element = self.wait_for_element_visible(order_locator)
        return element

                
