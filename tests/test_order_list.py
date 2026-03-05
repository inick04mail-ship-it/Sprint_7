import requests
from data import urls

class TestOrderList:

    def test_get_orders_list_success(self):
        
        response = requests.get(urls.ORDER_LIST_URL)
        
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        response_data = response.json()
        
        
        assert "orders" in response_data, "В ответе нет поля orders"
        
        
        assert isinstance(response_data["orders"], list), "orders должен быть списком"
        
        
        assert "pageInfo" in response_data, "В ответе нет поля pageInfo"
        
        print(f"Успешно: получен список заказов. Всего заказов в ответе: {len(response_data['orders'])}")
        if len(response_data['orders']) > 0:
            print(f"Первый заказ имеет track: {response_data['orders'][0].get('track', 'нет track')}")
