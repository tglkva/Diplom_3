import requests
from data import *
from faker import Faker
import string
import random
import allure

def create_user():
    user_data = {
        "username": "testuser123",
        "email": "test@example.com",
        "password": "securepassword123"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )
    
    assert response.status_code == 201, "Регистрация не прошла успешно"
    
    return {
        "username": user_data["username"],
        "password": user_data["password"],
        "user_id": response.json().get("user_id")  
    }


fake = Faker()

def create_user_data():

    return {
        "email": generate_unique_email(),
        "password": generate_secure_password(),
        "name": fake.name()
    }

def generate_unique_email():

    username = fake.user_name().replace('_', '').lower()
    random_suffix = ''.join(random.choices(string.digits, k=4))
    return f"{username}{random_suffix}@yandex.ru"

def generate_secure_password(length=10):

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choices(characters, k=length))
        
    return password

def create_and_login_user():
    try:
        # Генерируем уникальные учетные данные
        email = generate_unique_email()
        password = generate_secure_password()
        name = "Анна"
        
        # Регистрация
        register_response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json={
                "email": email,  # Используем сохраненный email
                "password": password,  # Используем сохраненный password
                "name": name
            }
        )
        
        # Проверяем статус регистрации
        register_response.raise_for_status()
        
        # Авторизация
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={
                "email": email,
                "password": password
            }
        )
        
        # Проверяем статус авторизации
        login_response.raise_for_status()
        
        login_result = login_response.json()
        
        # Проверяем наличие токена
        assert "accessToken" in login_result, "Токен не найден в ответе"
        
        return {
            "email": email,
            "password": password,
            "accessToken": login_result["accessToken"]
        }
    
    except requests.exceptions.HTTPError as e:
        print(f"Ошибка при регистрации/авторизации: {e}")
        try:
            print(f"Ответ сервера: {register_response.text}")
        except Exception as ex:
            print(f"Ошибка при получении ответа сервера: {ex}")
        raise
    
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        raise


def create_order():
        # Создаем заказ через API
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
        yield order_number