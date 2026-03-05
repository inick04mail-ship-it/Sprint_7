import pytest
import requests
import random
from data import urls
from helpers.data_generator import register_new_courier_and_return_login_password

@pytest.fixture
def create_and_delete_courier():
    """Фикстура создаёт курьера и возвращает его данные, после теста удаляет"""
    courier_data = register_new_courier_and_return_login_password()
    assert len(courier_data) == 3, "Не удалось создать курьера"
    
    login = courier_data[0]
    password = courier_data[1]
    first_name = courier_data[2]
    
    
    login_payload = {"login": login, "password": password}
    login_response = requests.post(urls.COURIER_LOGIN_URL, json=login_payload)
    
    courier_id = None
    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
    
    
    yield {"login": login, "password": password, "firstName": first_name, "id": courier_id}
    
    
    if courier_id:
        delete_url = f"{urls.COURIER_CREATE_URL}/{courier_id}"
        delete_response = requests.delete(delete_url)
        if delete_response.status_code == 200:
            print(f"Курьер с id {courier_id} успешно удалён")
        else:
            print(f"Не удалось удалить курьера с id {courier_id}: {delete_response.status_code}")
    else:
        print("Не удалось получить id курьера для удаления")

class TestCourierLogin:

    def test_courier_login_success(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        print(f"Пробуем залогиниться под логином: {login}")
        
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post(urls.COURIER_LOGIN_URL, json=payload)
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        response_data = response.json()
        assert "id" in response_data, "В ответе нет поля id"
        assert isinstance(response_data["id"], int), "id должен быть числом"
        print(f"Успешно: получен id курьера: {response_data['id']}")

    def test_courier_login_wrong_password_fails(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        wrong_password = "wrong_password_123"
        print(f"Пробуем залогиниться с логином {login} и неверным паролем")
        
        payload = {
            "login": login,
            "password": wrong_password
        }
        response = requests.post(urls.COURIER_LOGIN_URL, json=payload)
        
        assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_LOGIN_404_MESSAGE
        print(f"Успешно: неверный пароль вернул 404 и сообщение '{response.json()['message']}'")

    def test_courier_login_nonexistent_user_fails(self):
        random_login = "user_" + str(random.randint(10000, 99999))
        random_password = "pass_" + str(random.randint(10000, 99999))
        print(f"Пробуем залогиниться под несуществующим пользователем: {random_login}")
        
        payload = {
            "login": random_login,
            "password": random_password
        }
        response = requests.post(urls.COURIER_LOGIN_URL, json=payload)
        
        assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_LOGIN_404_MESSAGE
        print(f"Успешно: несуществующий пользователь вернул 404 и сообщение '{response.json()['message']}'")

    def test_courier_login_missing_password_fails(self, create_and_delete_courier):
        login = create_and_delete_courier["login"]
        
        payload = {
            "login": login,
            "password": ""
        }
        
        print(f"Пробуем залогиниться с пустым паролем, логин: {login}")
        response = requests.post(urls.COURIER_LOGIN_URL, json=payload)
        
        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_LOGIN_400_MESSAGE
        print(f"Успешно: пустой пароль вернул 400 и сообщение '{response.json()['message']}'")

    def test_courier_login_missing_login_fails(self, create_and_delete_courier):
        password = create_and_delete_courier["password"]
        
        payload = {
            "password": password
        }
        print("Пробуем залогиниться без логина")
        
        response = requests.post(urls.COURIER_LOGIN_URL, json=payload)
        
        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_LOGIN_400_MESSAGE
        print(f"Успешно: запрос без логина вернул 400 и сообщение '{response.json()['message']}'")