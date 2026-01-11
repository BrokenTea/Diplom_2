import allure
import pytest
from data.test_data import TestData


@allure.feature("Авторизация пользователя")
@allure.story("API: POST /api/auth/login")
class TestLoginUser:

    @allure.title("Проверка успешного входа под существующим пользователем")
    def test_login_with_existing_user(self, user_api, generate_user):
        user_data = generate_user()
        user_api.create_user(user_data)
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        login_response = user_api.login_user(credentials)

        assert login_response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Проверка код ответа 200 при успешном входе")
    def test_login_status_code(self, user_api, generate_user):
        user_data = generate_user()
        user_api.create_user(user_data)
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        login_response = user_api.login_user(credentials)

        assert login_response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Проверка наличия обязательных полей в ответе при успешном входе")
    @pytest.mark.parametrize("required_field", TestData.api.SUCCESS_RESPONSE_KEYS["login"])
    def test_login_response_has_required_field(self, user_api, generate_user, required_field):
        user_data = generate_user()
        user_api.create_user(user_data)
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        login_response = user_api.login_user(credentials)
        response_data = login_response.json()

        assert required_field in response_data

    @allure.title("Проверка наличия полей в объекте user при успешном входе")
    @pytest.mark.parametrize("field_name", TestData.api.SUCCESS_RESPONSE_KEYS["user_info"])
    def test_login_response_user_contains_fields(self, user_api, generate_user, field_name):
        user_data = generate_user()
        user_api.create_user(user_data)
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        login_response = user_api.login_user(credentials)
        response_data = login_response.json()
        user_obj = response_data["user"]
        
        assert field_name in user_obj

    @allure.title("Проверка входа с неверными учетными данными")
    @pytest.mark.parametrize("invalid_credentials", TestData.user.INVALID_CREDENTIALS)
    def test_login_with_invalid_credentials(self, user_api, invalid_credentials):
        login_response = user_api.login_user(invalid_credentials)

        assert login_response.status_code in [
            TestData.api.STATUS_CODES["UNAUTHORIZED"],
            TestData.api.STATUS_CODES["BAD_REQUEST"]
        ]

    @allure.title("Проверка сообщения об ошибке при входе с неверными учетными данными")
    @pytest.mark.parametrize("invalid_credentials", TestData.user.INVALID_CREDENTIALS)
    def test_login_with_invalid_credentials_error_message(self, user_api, invalid_credentials):
        login_response = user_api.login_user(invalid_credentials)
        response_data = login_response.json()
        
        assert response_data["message"] == TestData.api.ERROR_MESSAGES["INVALID_CREDENTIALS"]

    @allure.title("Проверка кода ответа при входе с пустыми полями")
    @pytest.mark.parametrize("empty_credentials", [
        {"email": "", "password": "TestPassword123!"},
        {"email": "test@test.com", "password": ""},
        {"email": "", "password": ""}
    ])
    def test_login_with_empty_fields_status_code(self, user_api, empty_credentials):
        login_response = user_api.login_user(empty_credentials)
        
        assert login_response.status_code == TestData.api.STATUS_CODES["UNAUTHORIZED"]
    
    @allure.title("Проверка сообщения об ошибке при входе с пустыми полями")
    @pytest.mark.parametrize("empty_credentials", [
        {"email": "", "password": "TestPassword123!"},
        {"email": "test@test.com", "password": ""},
        {"email": "", "password": ""}
    ])
    def test_login_with_empty_fields_error_message(self, user_api, empty_credentials):
        login_response = user_api.login_user(empty_credentials)
        response_data = login_response.json()
        
        assert response_data["message"] == TestData.api.ERROR_MESSAGES["INVALID_CREDENTIALS"]