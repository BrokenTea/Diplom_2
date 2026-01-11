from .api_base import ApiBase
from api.endpoints import Endpoints
import allure


class UserApi(ApiBase):
    def __init__(self):
        super().__init__(Endpoints.BASE_URL)
    
    @allure.step("Создать пользователя")
    def create_user(self, user_data):
        """Создание нового пользователя"""
        url = Endpoints.REGISTER
        headers = {"Content-Type": "application/json"}
        return self._post(url, headers=headers, json=user_data)
    
    @allure.step("Войти пользователем")
    def login_user(self, credentials):
        """Авторизация пользователя"""
        url = Endpoints.LOGIN
        headers = {"Content-Type": "application/json"}
        return self._post(url, headers=headers, json=credentials)
    
    @allure.step("Выйти из системы")
    def logout_user(self, refresh_token):
        """Выход пользователя из системы"""
        url = Endpoints.LOGOUT
        headers = {"Content-Type": "application/json"}
        return self._post(url, headers=headers, json={"token": refresh_token})