import pytest
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from pages.base_page import *
from selenium import webdriver
from data import *
from user_methods import *

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.param  
    
    if browser_name == 'chrome':
        driver = webdriver.Chrome(service=ChromeService())
    elif browser_name == 'firefox':
        driver = webdriver.Firefox(service=FirefoxService())
    
    yield driver  
    driver.quit() 


@pytest.fixture
def prepare_test_data():

        auth_data = create_and_login_user()
        
        headers = {
            "Authorization": f"{auth_data['accessToken']}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/orders",
            headers=headers,
            json={
                "ingredients": [
                    BUN_R2_D3, 
                    BUN_R2_D3, 
                    IMMORTAL_SHELLFISH_MEAT,
                    TRADITIONAL_GALACTIC_SAUCE
                ]
            }
        )
        
        response.raise_for_status()
        
        order_response = response.json()
        
        order_number = order_response["order"]["number"]  
        
        yield {
            "number": order_number  
        }
        


