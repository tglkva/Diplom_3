from pages.base_page import BasePage
from all_locators.order_feed_locators import OrderFeedPageLocators as OFL
from selenium.webdriver.common.action_chains import ActionChains
from conftest import *
import allure
from selenium.webdriver.common.by import By


class OrderFeedPage(BasePage):

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)  
        self.locators = OFL

    @allure.step("Открываем страницу ленты заказов")
    def open_order_feed_page(self):
        self.open(OFL.ORDER_FEED_PAGE)
        self.wait_for_element_visible(OFL.ORDER_FEED_TEXT)

    @allure.step("Проверяем наличие заказа в списке 'В работе'")
    def is_order_present_in_list(self, order_number):
        xpath = f"//ul[@class='OrderFeed_orderList_cBvyi']//div[contains(text(), '{order_number}')]"
        
        try:
            self.driver.find_element(By.XPATH, xpath)
            return True  
        except:
            return False  


    @allure.step("Прокручиваем до элемента")
    def scroll_to_element(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)

    @allure.step("Удаляем скрытые элементы")
    def remove_overlapping_elements(self):


        self.driver.execute_script('''
            document.querySelectorAll('[aria-hidden="true"]').forEach(element => {
                element.style.display = 'none';
            });
        ''')
        
        self.driver.execute_script('''
            document.querySelectorAll(':scope *').forEach(element => {
                if (window.getComputedStyle(element).opacity === '0') {
                    element.style.display = 'none';
                }
            });
        ''')

        self.driver.execute_script('''
            document.querySelectorAll('.modal, .popup, .overlay, .modal-window, .popover').forEach(element => {
                element.style.display = 'none';
            });
        ''')
        
        self.driver.execute_script('''
            document.querySelectorAll('.loading, .spinner, .loader').forEach(element => {
                element.remove();
            });
        ''')
        
        self.driver.execute_script('''
            document.querySelectorAll('.notification, .message, .alert').forEach(element => {
                element.style.display = 'none';
            });
        ''')
    @allure.step("Ждем появление номера заказа")
    def wait_for_order_number(self, order_number):
            xpath = f"//div[contains(text(), '{order_number}')]"
            self.wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            
                
