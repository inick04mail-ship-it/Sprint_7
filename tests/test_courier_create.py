import requests
import random
import pytest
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

class TestCreateCourier:

    def test_create_courier_success(self):
        """Тест проверяет успешное создание курьера"""
        
        random_num = random.randint(1000, 9999)
        login = f"login_{random_num}"
        password = f"pass_{random_num}"
        first_name = f"name_{random_num}"
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        print(f"Создаём курьера с логином: {login}")
        response = requests.post(urls.COURIER_CREATE_URL, json=payload)
        
        
        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        assert response.json() == {"ok": True}, f"Ожидался ответ {{'ok': true}}, получен {response.json()}"
        
        login_payload = {"login": login, "password": password}
        login_response = requests.post(urls.COURIER_LOGIN_URL, json=login_payload)
        
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_url = f"{urls.COURIER_CREATE_URL}/{courier_id}"
            delete_response = requests.delete(delete_url)
            if delete_response.status_code == 200:
                print(f"Курьер с id {courier_id} удалён")
            else:
                print(f"Ошибка удаления: {delete_response.status_code}")
        
        print("Ручка создания работает корректно.")

    def test_create_courier_duplicate_login_fails(self, create_and_delete_courier):
        """Проверка: нельзя создать двух курьеров с одинаковым логином"""
        
        login = create_and_delete_courier["login"]
        
       
        duplicate_payload = {
            "login": login,
            "password": "new_password_123",
            "firstName": "New Name"
        }
        
        print(f"Пробуем создать дубль с логином: {login}")
        response = requests.post(urls.COURIER_CREATE_URL, json=duplicate_payload)
        
       
        assert response.status_code == 409, f"Ожидался код 409, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_CREATE_409_MESSAGE
        print(f"Успешно: попытка создать дубль вернула 409 и сообщение '{response.json()['message']}'")
        
       

    def test_create_courier_missing_password_fails(self):
        """Проверка: нельзя создать курьера без пароля"""
        
        random_num = random.randint(1000, 9999)
        login = f"login_{random_num}"
        first_name = f"name_{random_num}"
        
        
        payload = {
            "login": login,
            "firstName": first_name
        }
        
        print(f"Пробуем создать курьера без пароля, логин: {login}")
        response = requests.post(urls.COURIER_CREATE_URL, json=payload)
        
       
        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
        assert response.json()["message"] == urls.COURIER_CREATE_400_MESSAGE
        print(f"Успешно: запрос без пароля вернул 400 и сообщение '{response.json()['message']}'")