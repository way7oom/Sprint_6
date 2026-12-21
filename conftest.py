import pytest
from selenium import webdriver
from locators.main_page_locators import MainPageLocators
from constants import YA_SCOOTER_URL, YA_DZEN

#Открыть браузер и зайти на сайт:
@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(YA_SCOOTER_URL)

    cookies_btn = driver.find_elements(*MainPageLocators.COOKIES_BTN)
    if cookies_btn:
        cookies_btn[0].click()
        
    yield driver
    driver.quit()
