from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver import Chrome, Firefox
from selenium.webdriver import ActionChains




class BasePage:

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)


    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
    
    def click_element_with_wait(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text
    
    def wait_for_clickable(self, locator, timeout=20):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return element

    def click_with_js(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def get_current_url(self):
        return self.driver.current_url

    def is_element_displayed(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_element_visible(self, locator, timeout=20):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def is_element_visible(self, locator):
        try:
            return self.find(locator).is_displayed()
        except:
            return False
        
    def drag_and_drop_with_wait(self, source_locator, target_locator, timeout=30):

            source_element = self.find(source_locator)
            target_element = self.find(target_locator)
            
            actions = ActionChains(self.driver)
                
            actions.click_and_hold(source_element)
                
            actions.move_to_element(target_element)
                
            actions.pause(1)
                
            actions.release(target_element)
                
            actions.perform()

    def execute_script(self, script):
        self.driver.execute_script(script)

    def is_element_present(self, locator):
        try:
            self.find(locator)
            return True
        except:
            return False