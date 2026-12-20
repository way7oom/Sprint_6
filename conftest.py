import pytest
from selenium import webdriver
from locators.page_locators import PageLocators 

YA_SCOOTER_URL = "https://qa-scooter.praktikum-services.ru/" #Переход на сайт "ЯндексСамокат"
YA_DZEN = "https://dzen.ru/?yredirect=true" #Переход на сайт "Дзен"

#Открыть браузер и зайти на сайт:
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(YA_SCOOTER_URL)

    cookies_btn = driver.find_elements(*PageLocators.COOKIES_BTN)
    if cookies_btn:
        cookies_btn[0].click()
        
    yield driver
    driver.quit()
