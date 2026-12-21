from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators 
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from constants import YA_DZEN

#Создаем класс с методами для главной страницы:
class MainPage(BasePage):

    #Метод по клику на кнопку заказать вверху главной страницы:
    def click_top_order_btn(self):
        self.click(MainPageLocators.TOP_ORDER_BTN)
        self.wait_visible(OrderPageLocators.PAGE_ORDER)
        return self.find_element(OrderPageLocators.NEXT_BTN).is_displayed()

    #Метод по клику на кнопку заказать внизу главной страницы:
    def click_bottom_order_btn(self):
        element = self.find_element(MainPageLocators.ORDER_BOTTOM_BTN)
        self.scroll_page(element)
        element = self.wait_clickable(MainPageLocators.ORDER_BOTTOM_BTN).click()        
        self.wait_visible(OrderPageLocators.PAGE_ORDER)
        return self.find_element(OrderPageLocators.NEXT_BTN).is_displayed()

    #Метод по клику на вопросы о важном:
    def click_question(self, item_id):
        element = self.find_element((By.ID, MainPageLocators.QUESTION[1].format(item_id)))                  
        self.scroll_page(element)              
        self.wait_clickable(element)
        self.click_js(element)       

    #Метод получения ответа:    
    def get_answer(self, item_id):
        locator = ((By.ID, MainPageLocators.ANSWER[1].format(item_id)))
        wait_text = self.wait_visible(locator)
        return wait_text.text
    
    #Найти логотип "ЯндексСамокат" и кликнуть по "Яндекс": 
    def click_btn_ya(self):         
        self.click(MainPageLocators.LOGO_YANDEX)             
        self.switch_window()
        self.wait_url(YA_DZEN)
        return YA_DZEN in self.current_url()
    #Найти логотип "ЯндексСамокат" и кликнуть по "Самокат":

    def click_btn_samokat(self):          
        self.click(MainPageLocators.LOGO_SCOOTER)
        self.wait_visible(MainPageLocators.TOP_ORDER_BTN)
        return self.find_element(MainPageLocators.TOP_ORDER_BTN).is_displayed()     
