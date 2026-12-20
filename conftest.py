import pytest
from selenium import webdriver
from locators.page_locators import PageLocators
import random
from selenium.webdriver.common.by import By

#Открыть браузер и зайти на сайт:
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(PageLocators.YA_SCOOTER_URL)

    cookies_btn = driver.find_elements(By.XPATH, "//button[text()='да все привыкли']")
    if cookies_btn:
        cookies_btn[0].click()
        
    yield driver
    driver.quit()

#Генерация данных:
@pytest.fixture
def user_data_top():
    random_number = random.randint(1000000000, 9999999999)
    return {
        "name": "Валентин",
        "surname": "Самокатов",
        "address": "улица Куралесова 36",
        "metro_station": "Римская",
        "phone": f"+7{random_number}"
    }
@pytest.fixture
def user_data_bottom():
    random_number = random.randint(1000000000, 9999999999)
    return {
        "name": "Виктор",
        "surname": "Скутеров",
        "address": "улица Ленина 10",
        "metro_station": "Черкизовская",
        "phone": f"+7{random_number}"
    }
