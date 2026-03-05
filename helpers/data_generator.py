import requests
import random
import string


def register_new_courier_and_return_login_password():
   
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

    
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

   
    return login_pass




import random



# Генерация данных случайного заказа
def generate_random_order_data():
    # Списки для случайного выбора
    first_names = ["Иван", "Петр", "Коля", "Виктор", "Георгий"]
    last_names = ["Иванов", "Петров", "Николаев", "Викторов", "Георгиев"]
    addresses = ["Москва, ул. Ленина, д.1", "Москва, пр-т Мира, д.42", "СПб, Невский пр-т, д.10"]
    phones = ["+79001234567", "+79119876543", "+78005553535"]
    comments = ["Позвонить за час", "Оставить у двери", "Домофон 42"]
    colors_options = [["BLACK"], ["GREY"], ["BLACK", "GREY"], []] # Цвета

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
