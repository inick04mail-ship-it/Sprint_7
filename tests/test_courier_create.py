import requests
import random
import allure
import pytest
from data import urls

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, create_courier_and_cleanup):
        with allure.step("Подготовка данных нового курьера"):
            random_num = random.randint(1000, 9999)
            login = f"login_{random_num}"
            password = f"pass_{random_num}"
            first_name = f"name_{random_num}"

        with allure.step("Отправка запроса на создание курьера"):
            response = create_courier_and_cleanup(login, password, first_name)

        with allure.step("Проверка ответа"):
            assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
            assert response.json() == {"ok": True}, f"Ожидался ответ {{'ok': true}}, получен {response.json()}"

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_courier_duplicate_login_fails(self, create_and_delete_courier):
        with allure.step("Подготовка данных для дубликата курьера"):
            login = create_and_delete_courier["login"]
            duplicate_payload = {
                "login": login,
                "password": "new_password_123",
                "firstName": "New Name"
            }

        with allure.step("Отправка запроса на создание дубликата"):
            response = requests.post(urls.COURIER_CREATE_URL, json=duplicate_payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 409, f"Ожидался код 409, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_CREATE_409_MESSAGE

    @allure.title("Нельзя создать курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field, payload", [
        ("password", lambda l, p, f: {"login": l, "firstName": f}),  
        ("login", lambda l, p, f: {"password": p, "firstName": f}),  
       
    ])
    def test_create_courier_missing_required_field_fails(self, missing_field, payload):
        with allure.step(f"Подготовка данных без поля {missing_field}"):
            random_num = random.randint(1000, 9999)
            login = f"login_{random_num}"
            password = f"pass_{random_num}"
            first_name = f"name_{random_num}"
            
            request_payload = payload(login, password, first_name)

        with allure.step(f"Отправка запроса на создание курьера без поля {missing_field}"):
            response = requests.post(urls.COURIER_CREATE_URL, json=request_payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_CREATE_400_MESSAGE


#комент