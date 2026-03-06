import requests
import random
import string
from data import urls

def register_new_courier_and_return_login_password():
    """
    Регистрирует нового курьера и возвращает его данные
    """
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login_pass = []
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(urls.COURIER_CREATE_URL, json=payload)

    if response.status_code == 201:
        login_pass.extend([login, password, first_name])

    return login_pass

def generate_random_order_data():
    first_names = ["Иван", "Петр", "Коля", "Виктор", "Георгий"]
    last_names = ["Иванов", "Петров", "Николаев", "Викторов", "Георгиев"]
    addresses = ["Москва, ул. Ленина, д.1", "Москва, пр-т Мира, д.42", "СПб, Невский пр-т, д.10"]
    phones = ["+79001234567", "+79119876543", "+78005553535"]
    comments = ["Позвонить за час", "Оставить у двери", "Домофон 42"]
    colors_options = [["BLACK"], ["GREY"], ["BLACK", "GREY"], []]

    order_data = {
        "firstName": random.choice(first_names),
        "lastName": random.choice(last_names),
        "address": random.choice(addresses),
        "metroStation": random.randint(1, 20),
        "phone": random.choice(phones),
        "rentTime": random.randint(1, 7),
        "deliveryDate": "2026-12-01",
        "comment": random.choice(comments),
        "color": random.choice(colors_options)
    }
    return order_data



#комент