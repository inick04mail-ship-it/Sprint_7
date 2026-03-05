import requests
import pytest
from data import urls
from helpers.data_generator import generate_random_order_data

class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        
        order_data = generate_random_order_data()
      
        order_data["color"] = color
        
        print(f"Создаём заказ с цветом: {color if color else 'без цвета'}")
        
        
        response = requests.post(urls.ORDER_CREATE_URL, json=order_data)
        
      
        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        response_data = response.json()
        assert "track" in response_data, "В ответе нет поля track"
        assert isinstance(response_data["track"], int), "track должен быть числом"
        print(f"Успешно: заказ создан, track номер: {response_data['track']}")