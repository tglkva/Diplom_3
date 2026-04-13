import requests
from data import *
from faker import Faker
import string
import random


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

        email = generate_unique_email()
        password = generate_secure_password()
        name = "Анна"
        
        register_response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json={
                "email": email, 
                "password": password,  
                "name": name
            }
        )
        
        register_response.raise_for_status()
        
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={
                "email": email,
                "password": password
            }
        )
        
        login_response.raise_for_status()
        
        login_result = login_response.json()
        
        
        return {
            "email": email,
            "password": password,
            "accessToken": login_result["accessToken"]
        }
    


def create_order():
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
        return order_number