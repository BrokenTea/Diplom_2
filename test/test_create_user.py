import allure
import pytest
from data.test_data import TestData


@allure.feature("Создание пользователя")
@allure.story("API: POST /api/auth/register")
class TestCreateUniqueUser:
    
    @allure.title("Проверка успешного создания пользователя")
    def test_create_user(self, user_api, unique_user_data):
        response = user_api.create_user(unique_user_data)
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Проверяем код ответа 200 при успешном создание пользователя")
    def test_create_user_status_code(self, user_api, unique_user_data):
        response = user_api.create_user(unique_user_data)
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Проверка структуры ответа при создании пользователя")
    @pytest.mark.parametrize("field", TestData.api.SUCCESS_RESPONSE_KEYS["register"])
    def test_create_user_response_structure(self, user_api, generate_user, field):
        user_data = generate_user()
        response = user_api.create_user(user_data)
        
        # Проверяем статус код перед проверкой структуры
        assert response.status_code == TestData.api.STATUS_CODES["OK"]
        
        response_json = response.json()
        assert field in response_json

    @allure.title("Проверка, что пользователь не создается с данными уже зарегистрированого пользователя")
    def test_create_existing_user(self, user_api, existing_user_data):
        response = user_api.create_user(existing_user_data)
        assert response.status_code == TestData.api.STATUS_CODES["FORBIDDEN"]

    @allure.title("Проверяем код ответа 403 при попытке создания уже зарегистрированого пользователя")
    def test_create_existing_user_status_code(self, user_api, existing_user_data):
        response = user_api.create_user(existing_user_data)
        assert response.status_code == TestData.api.STATUS_CODES["FORBIDDEN"]

    @allure.title("Проверка сообщения об ошибке при создании зарегистрированого пользователя")
    def test_create_existing_user_error_message(self, user_api, existing_user_data):
        response = user_api.create_user(existing_user_data)
        response_json = response.json()
        assert response_json.get("message") == TestData.api.ERROR_MESSAGES["USER_ALREADY_EXISTS"]

    @allure.title("Проверка, что пользователь не создается с пустым полем")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_field(self, user_api, generate_user, field):
        user_data = generate_user()
        user_data[field] = ""
        response = user_api.create_user(user_data)
        assert response.status_code == TestData.api.STATUS_CODES["FORBIDDEN"]

    @allure.title("Проверка кода ответа при создании пользователя с пропущенным полем")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_field_status_code(self, user_api, generate_user, field):
        user_data = generate_user()
        user_data[field] = ""
        response = user_api.create_user(user_data)
        assert response.status_code == TestData.api.STATUS_CODES["FORBIDDEN"]

    @allure.title("Проверка сообщения об ошибке при создании пользователя с пропущенным полем")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_field_error_message(self, user_api, generate_user, field):
        user_data = generate_user()
        user_data[field] = ""
        response = user_api.create_user(user_data)
        response_json = response.json()
        assert response_json.get("message") == TestData.api.ERROR_MESSAGES["REQUIRED_FIELDS_MISSING"]