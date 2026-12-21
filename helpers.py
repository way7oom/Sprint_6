import random

#Генерация данных:
def generate_user_data(name, surname, address, metro_station):
    random_number = random.randint(1000000000, 9999999999)
    return {
        "name": name,
        "surname": surname,
        "address": address,
        "metro_station": metro_station,
        "phone": f"+7{random_number}"
    }
