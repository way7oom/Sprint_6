from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.page_locators import PageLocators 
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from conftest import YA_DZEN

#Создаем класс с методами для главной страницы:
class MainPage(BasePage):

    #Метод по клику на кнопку заказать вверху главной страницы:
    def click_top_order_btn(self):
        self.driver.find_element(*PageLocators.TOP_ORDER_BTN).click()
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.PAGE_ORDER))
        return self.driver.find_element(*PageLocators.NEXT_BTN).is_displayed()

    #Метод по клику на кнопку заказать внизу главной страницы:
    def click_bottom_order_btn(self):
        element = self.driver.find_element(*PageLocators.ORDER_BOTTOM_BTN)
        self.scroll_page(element)
        element = WebDriverWait(self.driver, 15).until(expected_conditions.element_to_be_clickable(PageLocators.ORDER_BOTTOM_BTN)).click()        
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.PAGE_ORDER))
        return self.driver.find_element(*PageLocators.NEXT_BTN).is_displayed()

    #Метод по клику на вопросы о важном:
    def click_question(self, item_id):
        element = self.driver.find_element(By.ID, PageLocators.QUESTION[1].format(item_id))        
        self.scroll_page(element)
        WebDriverWait(self.driver, 15).until(expected_conditions.element_to_be_clickable(element)).click()        

    #Метод получения ответа:    
    def get_answer(self, item_id):
        locator = (By.ID, PageLocators.ANSWER[1].format(item_id))
        wait_text = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
        return wait_text.text

    def click_btn_ya(self):
        #Найти логотип "ЯндексСамокат" и кликнуть по "Яндекс":  
        self.driver.find_element(*PageLocators.LOGO_YANDEX).click()              
        self.driver.switch_to.window(self.driver.window_handles[1])
        WebDriverWait(self.driver, 15).until(expected_conditions.url_contains(YA_DZEN))
        return YA_DZEN in self.driver.current_url

    def click_btn_samokat(self):
        #Найти логотип "ЯндексСамокат" и кликнуть по "Самокат":  
        self.driver.find_element(*PageLocators.LOGO_SCOOTER).click() 
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.TOP_ORDER_BTN))
        return self.driver.find_element(*PageLocators.TOP_ORDER_BTN).is_displayed()     
