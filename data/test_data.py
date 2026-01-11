from .generators import TestDataGenerator
from typing import Dict, List, Any

class UserTestData:
    """Класс для хранения тестовых данных пользователей"""
    
    # Существующий пользователь для тестов
    EXISTING_USER = {
        "email": "existing_user@test.com",
        "password": "TestPassword123!",
        "name": "Существующий Пользователь"
    }
    
    # Неверные учетные данные для тестов авторизации
    INVALID_CREDENTIALS = [
        {"email": "nonexistent@test.com", "password": "WrongPassword123!"},
        {"email": "wrong@email.com", "password": "wrongpass"},
        {"email": EXISTING_USER["email"], "password": "wrongpassword"},
        {"email": "", "password": "somepassword"},
        {"email": "test@test.com", "password": ""}
    ]
    
    @staticmethod
    def get_unique_user() -> Dict[str, str]:
        """Получение данных уникального пользователя"""
        return TestDataGenerator.user.generate_user()

class OrderTestData:
    """Класс для хранения тестовых данных заказов"""
    
    @staticmethod
    def get_invalid_ingredients(count: int = 2) -> List[str]:
        """Получение невалидных ингредиентов"""
        return TestDataGenerator.ingredient.generate_invalid_ingredients_list(count)
    

class ApiResponseData:
    """Класс для хранения ожидаемых ответов API"""
    
    # Коды состояния HTTP
    STATUS_CODES = {
        "OK": 200,
        "CREATED": 201,
        "BAD_REQUEST": 400,
        "UNAUTHORIZED": 401,
        "FORBIDDEN": 403,
        "INTERNAL_SERVER_ERROR": 500
    }
    
    # Сообщения об ошибках
    ERROR_MESSAGES = {
        "USER_ALREADY_EXISTS": "User already exists",
        "REQUIRED_FIELDS_MISSING": "Email, password and name are required fields",
        "INVALID_CREDENTIALS": "email or password are incorrect",
        "INGREDIENTS_REQUIRED": "Ingredient ids must be provided",
        "UNAUTHORIZED": "You should be authorised",
        "EMAIL_ALREADY_EXISTS": "User with such email already exists",
        "SUCCESSFUL_LOGOUT": "Successful logout",
        "RESET_EMAIL_SENT": "Reset email sent",
        "PASSWORD_RESET_SUCCESS": "Password successfully reset"
    }
    
    # Ключи успешных ответов
    SUCCESS_RESPONSE_KEYS = {
        "register": ["success", "user", "accessToken", "refreshToken"],
        "login": ["success", "accessToken", "refreshToken", "user"],
        "user_info": ["email", "name"],
        "order_root": ["success", "name", "order"],
        "order_object": ["number", "_id", "ingredients", "status", "createdAt", "updatedAt"],
        "logout": ["success", "message"],
        "password_reset": ["success", "message"]
    }

# Фасадный класс для удобного доступа ко всем данным
class TestData:
    """Основной класс для доступа ко всем тестовым данным"""
    
    user = UserTestData
    order = OrderTestData
    api = ApiResponseData
    
    # Генераторы данных
    generators = TestDataGenerator