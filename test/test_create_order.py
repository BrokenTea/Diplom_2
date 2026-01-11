import pytest
import allure
from pages.user_api import UserApi
from pages.order_api import OrderApi
from data.test_data import TestData
from data.generators import IngredientDataGenerator

@allure.feature("Создание заказа")
class TestCreateOrderWithAuth:

    @allure.title("Тест: Проверяет что заказ можно создать с авторизацией")
    def test_order_can_be_created_with_auth(self, order_with_two_ingredients):
        response = order_with_two_ingredients["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Тест: Проверяет код ответа при создании заказа с авторизацией")
    def test_response_code_with_auth(self, order_with_two_ingredients):
        response = order_with_two_ingredients["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]
    
    @pytest.mark.parametrize("root_keys", [
        TestData.api.SUCCESS_RESPONSE_KEYS["order_root"],
    ])
    @allure.title("Тест: Проверка наличия обязательных полей при создании заказа с авторизацией")
    def test_response_root_structure(self, order_with_two_ingredients, root_keys):
        response_data = order_with_two_ingredients["response"].json()
        
        for key in root_keys:
            assert key in response_data
    
    @pytest.mark.parametrize("order_keys", [
        TestData.api.SUCCESS_RESPONSE_KEYS["order_object"],
    ])
    @allure.title("Тест: Проверка структуры объекта order в ответе при создании заказа с авторизацией")
    def test_response_order_structure(self, order_with_two_ingredients, order_keys):
        response_data = order_with_two_ingredients["response"].json()
        order_object = response_data["order"]
        
        for key in order_keys:
            assert key in order_object

    @pytest.mark.parametrize("field,expected_value", [
        ("success", True),
        ("name", "Флюоресцентный бессмертный бургер"),
    ])
    @allure.title("Тест: Проверка, что обязательные поля в теле ответа содержат соответствующие данные при создании заказа с авторизацией")
    def test_response_body_data_with_auth(self, order_with_two_ingredients, field, expected_value):
        response_data = order_with_two_ingredients["response"].json()
        
        assert response_data[field] == expected_value
        
    @allure.title("Тест: Проверяем, что заказ появился в системе (с авторизацией) при создании заказа с авторизацией")
    def test_order_appears_in_system_with_auth(self, order_api, order_with_two_ingredients, authenticated_user):
        create_data = order_with_two_ingredients["response"].json()
        order_number = create_data["order"]["number"]
        
        orders_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_data = orders_response.json()
        
        order_numbers = [order["number"] for order in orders_data["orders"]]
        assert order_number in order_numbers

    @allure.title("Тест: Проверяет что заказ можно создать без авторизации")
    def test_order_can_be_created_without_auth(self, order_without_auth):
        response = order_without_auth["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Тест: Проверяет код ответа при создании заказа без авторизации")
    def test_response_code_without_auth(self, order_without_auth):
        response = order_without_auth["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @pytest.mark.parametrize("root_keys", [
        TestData.api.SUCCESS_RESPONSE_KEYS["order_root"],
    ])
    @allure.title("Тест: Проверка корневой структуры ответа при создании заказа без авторизации")
    def test_response_root_structure_without_auth(self, order_without_auth, root_keys):
        response_data = order_without_auth["response"].json()
        
        for key in root_keys:
            assert key in response_data

    @allure.title("Тест: Проверка структуры объекта заказа при создании без авторизации")
    def test_response_order_structure_without_auth(self, order_without_auth):
        response_data = order_without_auth["response"].json()
        order_object = response_data["order"]
        
        assert list(order_object.keys()) == ["number"]

    @allure.title("Тест: Проверяем, что заказ не появился в списке пользователя без авторизации")
    def test_order_not_in_user_list_without_auth(self, order_api, registered_and_logged_in_user, ingredients_data):
            
        real_ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
        access_token = registered_and_logged_in_user["access_token"]
        
        orders_before = order_api.get_user_orders(access_token)
        orders_count_before = len(orders_before.json().get("orders", [])) if orders_before.status_code == 200 else 0
        
        order_api.create_order(ingredients=real_ingredients)
        
        orders_after = order_api.get_user_orders(access_token)
        orders_count_after = len(orders_after.json().get("orders", [])) if orders_after.status_code == 200 else 0
        
        assert orders_count_after == orders_count_before

    @allure.title("Тест: Проверяет что заказ можно создать с ингредиентами")
    def test_order_with_ingredients_can_be_created(self, order_with_two_ingredients):
        response = order_with_two_ingredients["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Тест: Проверяет код ответа при создании заказа с ингредиентами")
    def test_response_code_with_ingredients(self, order_with_two_ingredients):
        response = order_with_two_ingredients["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @pytest.mark.parametrize("root_keys", [
        TestData.api.SUCCESS_RESPONSE_KEYS["order_root"],
    ])
    @allure.title("Тест: Проверка корневой структуры ответа при создании заказа с ингредиентами")
    def test_response_root_with_ingredients(self, order_with_two_ingredients, root_keys):
        response_data = order_with_two_ingredients["response"].json()
        
        for key in root_keys:
            assert key in response_data

    @pytest.mark.parametrize("order_keys", [
        TestData.api.SUCCESS_RESPONSE_KEYS["order_object"],
    ])
    @allure.title("Тест: Проверка структуры order в ответе при создании заказа с ингредиентами")
    def test_response_order_with_ingredients(self, order_with_two_ingredients, order_keys):
        response_data = order_with_two_ingredients["response"].json()
        order_object = response_data["order"]
        
        for key in order_keys:
            assert key in order_object

    @allure.title("Тест: Проверка что ingredients содержат отправленные ингредиенты")
    def test_ingredients_contain_sent_ingredients(self, order_with_two_ingredients):
        sent_ingredient_ids = order_with_two_ingredients["ingredients"]
        response_data = order_with_two_ingredients["response"].json()
        received_ingredients = response_data["order"]["ingredients"]
        received_ids = [ingredient["_id"] for ingredient in received_ingredients]
        
        assert received_ids == sent_ingredient_ids

    @allure.title("Тест: Создание заказа с одним ингредиентом")
    def test_create_order_with_single_ingredient(self, order_with_single_ingredient):
        response = order_with_single_ingredient["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Тест: Создание заказа с несколькими ингредиентами")
    def test_create_order_with_multiple_ingredients(self, order_with_multiple_ingredients):
        response = order_with_multiple_ingredients["response"]
        assert response.status_code == TestData.api.STATUS_CODES["OK"]

    @allure.title("Тест: Проверяем, что заказ появился в системе при создании заказа с ингредиентами")
    def test_order_with_ingredients_appears_in_system(self, order_api, order_with_two_ingredients, authenticated_user):
        create_data = order_with_two_ingredients["response"].json()
        order_number = create_data["order"]["number"]
        
        orders_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_data = orders_response.json()
        
        found = any(order["number"] == order_number for order in orders_data.get("orders", []))
        
        assert found

    @allure.title("Тест: Проверяет что заказ не создался без ингредиентов")
    def test_order_cannot_be_created_without_ingredients(self, order_api, authenticated_user):
        empty_ingredients = []
        response = order_api.create_order(
            ingredients=empty_ingredients,
            token=authenticated_user["access_token"]
        )
        
        assert response.status_code == TestData.api.STATUS_CODES["BAD_REQUEST"]
    
    @allure.title("Тест: Проверяет код ответа при создании заказа без ингредиентов")
    def test_response_code_without_ingredients(self, order_api, authenticated_user):
        empty_ingredients = []
        response = order_api.create_order(
            ingredients=empty_ingredients,
            token=authenticated_user["access_token"]
        )
        
        assert response.status_code == TestData.api.STATUS_CODES["BAD_REQUEST"]
   
    @allure.title("Тест: Проверяет тело ответа при создании заказа без ингредиентов")
    def test_response_body_without_ingredients(self, order_api, authenticated_user):
        empty_ingredients = []
        response = order_api.create_order(
            ingredients=empty_ingredients,
            token=authenticated_user["access_token"]
        )
        response_data = response.json()
        
        assert "success" in response_data
        assert "message" in response_data

    @allure.title("Тест: Проверяет значения в теле ответа при создании заказа без ингредиентов")
    def test_response_body_without_ingredients_values(self, order_api, authenticated_user):
        empty_ingredients = []
        response = order_api.create_order(
            ingredients=empty_ingredients,
            token=authenticated_user["access_token"]
        )
        response_data = response.json()
        
        assert response_data["success"] is False
        assert response_data["message"] == TestData.api.ERROR_MESSAGES["INGREDIENTS_REQUIRED"]
     
    @allure.title("Тест: Проверяет что заказ без ингредиентов не появляется в списке заказов")
    def test_order_not_in_system_without_ingredients(self, order_api, authenticated_user):
        orders_before_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_before = orders_before_response.json().get("orders", [])
        order_count_before = len(orders_before)
        
        empty_ingredients = []
        order_api.create_order(
            ingredients=empty_ingredients,
            token=authenticated_user["access_token"]
        )
        
        orders_after_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_after = orders_after_response.json().get("orders", [])
        order_count_after = len(orders_after)
        
        assert order_count_after == order_count_before

    @allure.title("Тест: Проверяет что заказ не создался с неверным хешем ингредиентов")
    def test_order_cannot_be_created_with_invalid_hash(self, order_api, authenticated_user):
        invalid_ingredients = TestData.order.get_invalid_ingredients(2)
        response = order_api.create_order(
            ingredients=invalid_ingredients,
            token=authenticated_user["access_token"]
        )
        
        assert response.status_code == TestData.api.STATUS_CODES["INTERNAL_SERVER_ERROR"]
    
    @allure.title("Тест: Проверяет код ответа при создании заказа с неверным хешем")
    def test_response_code_with_invalid_hash(self, order_api, authenticated_user):
        invalid_ingredients = TestData.order.get_invalid_ingredients(2)
        response = order_api.create_order(
            ingredients=invalid_ingredients,
            token=authenticated_user["access_token"]
        )
        
        assert response.status_code == TestData.api.STATUS_CODES["INTERNAL_SERVER_ERROR"]
    
    @allure.title("Тест: Проверяет что заказ не появился в системе при неверном хеше")
    def test_order_not_in_system_with_invalid_hash(self, order_api, authenticated_user):
        orders_before_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_before = orders_before_response.json().get("orders", [])
        order_count_before = len(orders_before)
        
        invalid_ingredients = TestData.order.get_invalid_ingredients(2)
        order_api.create_order(
            ingredients=invalid_ingredients,
            token=authenticated_user["access_token"]
        )
        
        orders_after_response = order_api.get_user_orders(authenticated_user["access_token"])
        orders_after = orders_after_response.json().get("orders", [])
        order_count_after = len(orders_after)
        
        assert order_count_after == order_count_before

    @allure.title("Тест: Проверяет что заказ не создался со смешанными ингредиентами(с одним валидным и одним невалидным ингредиентом)")
    def test_order_cannot_be_created_with_mixed_ingredients(self, order_api, authenticated_user, ingredients_data):
        if len(ingredients_data) < 1:
            pytest.skip("Нет доступных ингредиентов")
            
        valid_ingredient = ingredients_data[0]["_id"]
        invalid_ingredient = IngredientDataGenerator.generate_invalid_hash()
            
        mixed_ingredients = [valid_ingredient, invalid_ingredient]
            
        response = order_api.create_order(
                ingredients=mixed_ingredients,
                token=authenticated_user["access_token"]
            )
            
        assert response.status_code != TestData.api.STATUS_CODES["OK"]