from locators.order_page_locators import OrderPageLocators
from locators.rent_page_locators import RentPageLocators 
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class OrderPage(BasePage):

    def order_form(self, user_data):
        self.find_element(OrderPageLocators.NAME).send_keys(user_data["name"])
        self.find_element(OrderPageLocators.SURNAME).send_keys(user_data["surname"])
        self.find_element(OrderPageLocators.ADDRESS).send_keys(user_data["address"])

        metro_name = user_data["metro_station"]
        metro_input = self.find_element(OrderPageLocators.METRO_STATION)
        metro_input.click()
        metro_input.send_keys(metro_name)
        self.wait_visible(OrderPageLocators.LIST_STATION)                
        option = self.wait_clickable((By.XPATH, f"//div[contains(@class, 'select-search__select')]//*[contains(text(), '{metro_name}')]"))
        option.click()
        

        self.find_element(OrderPageLocators.PHONE).send_keys(user_data["phone"])
        self.click(OrderPageLocators.NEXT_BTN)
        self.wait_visible(RentPageLocators.ORDER_CONFIRM_BTN)
        return self.find_element(RentPageLocators.ORDER_CONFIRM_BTN).is_displayed()