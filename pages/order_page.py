from locators.page_locators import PageLocators 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    def order_form(self, user_data):
        self.driver.find_element(*PageLocators.NAME).send_keys(user_data["name"])
        self.driver.find_element(*PageLocators.SURNAME).send_keys(user_data["surname"])
        self.driver.find_element(*PageLocators.ADDRESS).send_keys(user_data["address"])

        metro_name = user_data["metro_station"]
        metro_input = self.driver.find_element(*PageLocators.METRO_STATION)
        metro_input.click()
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.LIST_STATION))                
        metro_input.send_keys(metro_name)        
        option = WebDriverWait(self.driver, 20).until(expected_conditions.element_to_be_clickable((By.XPATH, f"//div[contains(@class, 'select-search__select')]//*[contains(text(), '{metro_name}')]")))
        option.click()

        self.driver.find_element(*PageLocators.PHONE).send_keys(user_data["phone"])
        self.driver.find_element(*PageLocators.NEXT_BTN).click()
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(PageLocators.ORDER_BOTTOM_BTN))