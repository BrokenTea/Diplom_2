from pages.api_base import ApiBase
from api.endpoints import Endpoints
import allure


class OrderApi(ApiBase):
    def __init__(self):
        super().__init__(Endpoints.BASE_URL)
    
    @allure.step("Создать заказ")
    def create_order(self, ingredients, token=None):
        """Создание нового заказа"""
        url = Endpoints.CREATE_ORDER
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = token
        
        return self._post(
            url, 
            headers=headers, 
            json={"ingredients": ingredients}
        )
    
    @allure.step("Получить заказы пользователя")
    def get_user_orders(self, token):
        """Получение заказов конкретного пользователя"""
        url = Endpoints.GET_USER_ORDERS
        headers = {
            "Content-Type": "application/json",
            "Authorization": token
        }
        return self._get(url, headers=headers)
    
    @allure.step("Получить все заказы")
    def get_all_orders(self):
        """Получение всех заказов (без авторизации)"""
        url = Endpoints.GET_ALL_ORDERS
        headers = {"Content-Type": "application/json"}
        return self._get(url, headers=headers)
    
    @allure.step("Получить информацию об ингредиентах")
    def get_ingredients(self):
        """Получение данных об ингредиентах"""
        url = Endpoints.GET_INGREDIENTS
        return self._get(url)