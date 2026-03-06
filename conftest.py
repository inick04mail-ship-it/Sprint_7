import pytest
import requests
import logging
import allure
from data import urls
from helpers.data_generator import register_new_courier_and_return_login_password

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.fixture
def create_and_delete_courier():
    """Фикстура создаёт курьера и возвращает его данные, после теста удаляет"""
    with allure.step("Создание курьера для теста"):
        courier_data = register_new_courier_and_return_login_password()
        if len(courier_data) != 3:
            pytest.fail("Не удалось создать курьера в фикстуре")
        
        login = courier_data[0]
        password = courier_data[1]
        first_name = courier_data[2]
    
    with allure.step("Получение ID созданного курьера"):
        login_payload = {"login": login, "password": password}
        login_response = requests.post(urls.COURIER_LOGIN_URL, json=login_payload)
        
        courier_id = None
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
    
    yield {"login": login, "password": password, "firstName": first_name, "id": courier_id}
    
    if courier_id:
        with allure.step(f"Удаление курьера с id {courier_id}"):
            delete_url = f"{urls.COURIER_CREATE_URL}/{courier_id}"
            delete_response = requests.delete(delete_url)
            if delete_response.status_code != 200:
                logger.error(f"Не удалось удалить курьера с id {courier_id}: {delete_response.status_code}")
    else:
        logger.warning("Не удалось получить id курьера для удаления")

@pytest.fixture
def create_courier_and_cleanup():
    """Фикстура для создания и автоматического удаления курьера"""
    created_couriers = []
    
    def _create_courier(login, password, first_name):
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(urls.COURIER_CREATE_URL, json=payload)
        if response.status_code == 201:
            login_response = requests.post(urls.COURIER_LOGIN_URL, 
                                         json={"login": login, "password": password})
            if login_response.status_code == 200:
                courier_id = login_response.json().get("id")
                created_couriers.append(courier_id)
        return response
    
    yield _create_courier
    
    for courier_id in created_couriers:
        try:
            delete_url = f"{urls.COURIER_CREATE_URL}/{courier_id}"
            delete_response = requests.delete(delete_url)
            if delete_response.status_code != 200:
                logger.error(f"Не удалось удалить курьера {courier_id}: {delete_response.status_code}")
        except Exception as e:
            logger.error(f"Ошибка при удалении курьера {courier_id}: {e}")


            #комент