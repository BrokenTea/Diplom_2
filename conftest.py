import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import allure
from data.test_data import TestData
from pages.user_api import UserApi
from pages.order_api import OrderApi
from data.generators import UserDataGenerator


@pytest.fixture(scope="function")
def user_api():
    """Фикстура для API пользователя"""
    return UserApi()


@pytest.fixture(scope="function")
def order_api():
    """Фикстура для API заказов"""
    return OrderApi()


@pytest.fixture(scope="function")
def unique_user_data():
    """Фикстура для генерации уникальных данных пользователя"""
    return TestData.generators.user.generate_user()


@pytest.fixture(scope="function")
def existing_user_data():
    """Фикстура для данных существующего пользователя"""
    return TestData.user.EXISTING_USER.copy()


@pytest.fixture(scope="function")
def authenticated_user(user_api, unique_user_data):
    """Фикстура для аутентифицированного пользователя"""
    # Создаем пользователя
    user_api.create_user(unique_user_data)
    
    # Авторизуемся
    credentials = {
        "email": unique_user_data["email"],
        "password": unique_user_data["password"]
    }
    login_response = user_api.login_user(credentials)
    assert login_response.status_code == 200
    
    response_data = login_response.json()
    return {
        "access_token": response_data["accessToken"],
        "refresh_token": response_data["refreshToken"],
        "user": response_data["user"]
    }


@pytest.fixture(scope="function")
def valid_ingredients():
    """Фикстура для валидных ингредиентов"""
    return TestData.order.VALID_INGREDIENTS[0]


@pytest.fixture(scope="function")
def generate_user():
    """Фикстура для генерации пользователя"""
    def _generate_user(prefix="testuser"):
        return UserDataGenerator.generate_user(prefix)
    return _generate_user


@pytest.fixture(scope="function")
def ingredients_data(order_api):
    """Получение реальных данных об ингредиентах из API"""
    response = order_api.get_ingredients()
    if response.status_code == 200:
        data = response.json()
        return data.get("data", [])
    return []

@pytest.fixture(scope="function")
def order_with_two_ingredients(order_api, authenticated_user, ingredients_data):
    """
    Фикстура для создания заказа с двумя ингредиентами и авторизацией.
    Возвращает словарь с ответом, данными заказа и ингредиентами.
    """
    if len(ingredients_data) < 2:
        pytest.skip("Недостаточно ингредиентов для теста")
    
    real_ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
    response = order_api.create_order(
        ingredients=real_ingredients,
        token=authenticated_user["access_token"]
    )
    
    return {
        "response": response,
        "order_data": response.json() if response.status_code == 200 else None,
        "ingredients": real_ingredients
    }


@pytest.fixture(scope="function")
def registered_and_logged_in_user(user_api, unique_user_data):
    """
    Фикстура для регистрации пользователя и получения access token.
    Возвращает словарь с access_token, данными пользователя и ответом авторизации.
    """
    # Создаем пользователя
    create_response = user_api.create_user(unique_user_data)
    if create_response.status_code != 200:
        pytest.skip(f"Не удалось создать пользователя: {create_response.status_code}")
    
    # Авторизуемся
    credentials = {
        "email": unique_user_data["email"],
        "password": unique_user_data["password"]
    }
    auth_response = user_api.login_user(credentials)
    if auth_response.status_code != 200:
        pytest.skip(f"Не удалось авторизоваться: {auth_response.status_code}")
    
    response_data = auth_response.json()
    return {
        "access_token": response_data["accessToken"],
        "user_data": unique_user_data,
        "auth_response": auth_response
    }


@pytest.fixture(scope="function")
def order_with_single_ingredient(order_api, authenticated_user, ingredients_data):
    """Фикстура для создания заказа с одним ингредиентом"""
    if len(ingredients_data) < 1:
        pytest.skip("Нет доступных ингредиентов")
    
    single_ingredient = [ingredients_data[0]["_id"]]
    response = order_api.create_order(
        ingredients=single_ingredient,
        token=authenticated_user["access_token"]
    )
    
    return {
        "response": response,
        "ingredients": single_ingredient
    }


@pytest.fixture(scope="function")
def order_with_multiple_ingredients(order_api, authenticated_user, ingredients_data):
    """Фикстура для создания заказа с несколькими ингредиентами"""
    if len(ingredients_data) < 3:
        pytest.skip("Недостаточно ингредиентов для теста")
    
    multiple_ingredients = [
        ingredients_data[0]["_id"],
        ingredients_data[1]["_id"],
        ingredients_data[2]["_id"]
    ]
    response = order_api.create_order(
        ingredients=multiple_ingredients,
        token=authenticated_user["access_token"]
    )
    
    return {
        "response": response,
        "ingredients": multiple_ingredients
    }


@pytest.fixture(scope="function")
def order_without_auth(order_api, ingredients_data):
    """Фикстура для создания заказа без авторизации"""
    if len(ingredients_data) < 2:
        pytest.skip("Недостаточно ингредиентов для теста")
    
    real_ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
    response = order_api.create_order(ingredients=real_ingredients)
    
    return {
        "response": response,
        "ingredients": real_ingredients
    }