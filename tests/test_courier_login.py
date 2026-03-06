import requests
import random
import allure
from data import urls

@allure.feature("Логин курьера")
class TestCourierLogin:

    @allure.title("Успешный логин курьера")
    def test_courier_login_success(self, create_and_delete_courier):
        with allure.step("Подготовка данных для логина"):
            login = create_and_delete_courier["login"]
            password = create_and_delete_courier["password"]
            payload = {"login": login, "password": password}

        with allure.step("Отправка запроса на логин"):
            response = requests.post(urls.COURIER_LOGIN_URL, json=payload)

        with allure.step("Проверка успешного ответа"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
            response_data = response.json()
            assert "id" in response_data, "В ответе нет поля id"
            assert isinstance(response_data["id"], int), "id должен быть числом"

    @allure.title("Логин с неверным паролем")
    def test_courier_login_wrong_password_fails(self, create_and_delete_courier):
        with allure.step("Подготовка данных с неверным паролем"):
            login = create_and_delete_courier["login"]
            payload = {"login": login, "password": "wrong_password_123"}

        with allure.step("Отправка запроса на логин"):
            response = requests.post(urls.COURIER_LOGIN_URL, json=payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_LOGIN_404_MESSAGE

    @allure.title("Логин несуществующего курьера")
    def test_courier_login_nonexistent_user_fails(self):
        with allure.step("Подготовка данных несуществующего пользователя"):
            random_login = "user_" + str(random.randint(10000, 99999))
            random_password = "pass_" + str(random.randint(10000, 99999))
            payload = {"login": random_login, "password": random_password}

        with allure.step("Отправка запроса на логин"):
            response = requests.post(urls.COURIER_LOGIN_URL, json=payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_LOGIN_404_MESSAGE

    @allure.title("Логин с пустым паролем")
    def test_courier_login_missing_password_fails(self, create_and_delete_courier):
        with allure.step("Подготовка данных с пустым паролем"):
            login = create_and_delete_courier["login"]
            payload = {"login": login, "password": ""}

        with allure.step("Отправка запроса на логин"):
            response = requests.post(urls.COURIER_LOGIN_URL, json=payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_LOGIN_400_MESSAGE

    @allure.title("Логин без логина")
    def test_courier_login_missing_login_fails(self, create_and_delete_courier):
        with allure.step("Подготовка данных без логина"):
            password = create_and_delete_courier["password"]
            payload = {"password": password}

        with allure.step("Отправка запроса на логин"):
            response = requests.post(urls.COURIER_LOGIN_URL, json=payload)

        with allure.step("Проверка ответа об ошибке"):
            assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
            assert response.json()["message"] == urls.COURIER_LOGIN_400_MESSAGE
#комент