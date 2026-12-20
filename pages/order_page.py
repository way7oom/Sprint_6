from locators.page_locators import PageLocators 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from pages.base_page import BasePage

class OrderPage(BasePage):

    def order_form(self, user_data):
        self.driver.find_element(*PageLocators.NAME).send_keys(user_data["name"])
        self.driver.find_element(*PageLocators.SURNAME).send_keys(user_data["surname"])
        self.driver.find_element(*PageLocators.ADDRESS).send_keys(user_data["address"])

        metro_name = user_data["metro_station"]
        metro_input = self.driver.find_element(*PageLocators.METRO_STATION)
        metro_input.click()
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.LIST_STATION))                
                
        option = WebDriverWait(self.driver, 20).until(expected_conditions.element_to_be_clickable((By.XPATH, f"//div[contains(@class, 'select-search__select')]//*[contains(text(), '{metro_name}')]")))
        option.click()
        metro_input.send_keys(metro_name)

        self.driver.find_element(*PageLocators.PHONE).send_keys(user_data["phone"])
        self.driver.find_element(*PageLocators.NEXT_BTN).click()
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.ORDER_BOTTOM_BTN))
        return self.driver.find_element(*PageLocators.ORDER_BOTTOM_BTN).is_displayed()