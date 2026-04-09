import pytest
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from pages.base_page import *
from selenium import webdriver
from data import *
from user_methods import *

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.param  # Получаем название браузера из параметров
    
    if browser_name == 'chrome':
        driver = webdriver.Chrome(service=ChromeService())
    elif browser_name == 'firefox':
        driver = webdriver.Firefox(service=FirefoxService())
    
    yield driver  # Возвращаем драйвер
    driver.quit() 


@pytest.fixture
def prepare_test_data():
    try:
        # Получаем учётные данные и токен
        auth_data = create_and_login_user()
        
        # Формируем заголовки
        headers = {
            "Authorization": f"{auth_data['accessToken']}",
            "Content-Type": "application/json"
        }
        
        # Создаём заказ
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
        
        # Проверяем статус ответа
        response.raise_for_status()
        
        order_response = response.json()
        
        # Извлекаем номер заказа (number) из ответа API
        order_number = order_response["order"]["number"]  # Учитываем структуру JSON из примера
        
        # Передаём номер заказа в тестовый контекст
        yield {
            "number": order_number  # Теперь переменная называется order_number
        }
        
    except requests.exceptions.HTTPError as e:
        print(f"Ошибка при создании заказа: {e}")
        if response:
            print(f"Статус ответа: {response.status_code}")
            try:
                print(f"Тело ответа: {response.text}")
            except Exception as ex:
                print(f"Ошибка при получении тела ответа: {ex}")
        raise