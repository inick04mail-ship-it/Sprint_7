import requests
import allure
from data import urls

@allure.feature("Список заказов")
class TestOrderList:

    @allure.title("Получение списка заказов")
    def test_get_orders_list_success(self):
        with allure.step("Отправка запроса на получение списка заказов"):
            response = requests.get(urls.ORDER_LIST_URL)

        with allure.step("Проверка структуры ответа"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
            
            response_data = response.json()
            
            assert "orders" in response_data, "В ответе нет поля orders"
            assert isinstance(response_data["orders"], list), "orders должен быть списком"
            assert "pageInfo" in response_data, "В ответе нет поля pageInfo"
            
            if len(response_data["orders"]) == 0:
                allure.attach("Внимание", "Список заказов пуст", allure.attachment_type.TEXT)


                #комент