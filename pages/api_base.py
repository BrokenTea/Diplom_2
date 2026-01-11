import requests
import allure

class ApiBase:
    def __init__(self, base_url):
        self.base_url = base_url
    
    @allure.step("Отправить POST запрос")
    def _post(self, url, headers=None, json=None):
        return requests.post(url, headers=headers, json=json)
    
    @allure.step("Отправить GET запрос")
    def _get(self, url, headers=None):
        return requests.get(url, headers=headers)
    
    @allure.step("Отправить PATCH запрос")
    def _patch(self, url, headers=None, json=None):
        return requests.patch(url, headers=headers, json=json)
    
    @allure.step("Отправить DELETE запрос")
    def _delete(self, url, headers=None):
        return requests.delete(url, headers=headers)