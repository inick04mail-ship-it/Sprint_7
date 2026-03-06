BASE_URL = "https://qa-scooter.praktikum-services.ru"

COURIER_CREATE_URL = f"{BASE_URL}/api/v1/courier"
COURIER_LOGIN_URL = f"{BASE_URL}/api/v1/courier/login"
ORDER_CREATE_URL = f"{BASE_URL}/api/v1/orders"
ORDER_LIST_URL = f"{BASE_URL}/api/v1/orders"

COURIER_CREATE_400_MESSAGE = "Недостаточно данных для создания учетной записи"
COURIER_CREATE_409_MESSAGE = "Этот логин уже используется. Попробуйте другой."
COURIER_LOGIN_400_MESSAGE = "Недостаточно данных для входа"
COURIER_LOGIN_404_MESSAGE = "Учетная запись не найдена"

#комент