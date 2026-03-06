import requests
import allure
import pytest
from data import urls
from helpers.data_generator import generate_random_order_data

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с разными цветами")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        with allure.step(f"Подготовка данных заказа с цветом {color if color else 'без цвета'}"):
            order_data = generate_random_order_data()
            order_data["color"] = color

        with allure.step("Отправка запроса на создание заказа"):
            response = requests.post(urls.ORDER_CREATE_URL, json=order_data)

        with allure.step("Проверка успешного создания заказа"):
            assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
            response_data = response.json()
            assert "track" in response_data, "В ответе нет поля track"
            assert isinstance(response_data["track"], int), "track должен быть числом"

            #комент