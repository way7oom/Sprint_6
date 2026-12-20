from locators.page_locators import PageLocators 
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

class RentPage(BasePage):

    def rent_form_page(self):
        #Найти поле "Когда привезти самокат" и ввести дату доставки:
        self.driver.find_element(*PageLocators.DATA_DELIVERY).send_keys('04.09.2026')
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(PageLocators.CALENDAR_DAY)).click()

        #Найти поле "Срок аренды", кликнуть по нему и в выпадющем списке выбрать количество дней аренды: 
        self.driver.find_element(*PageLocators.LEASE_TERM).click()
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(PageLocators.LIST_DAYS))
        self.driver.find_element(*PageLocators.RENTAL_DAYS).click()        

        #Найти чек-бокс "Черный жемчуг" и кликнуть по нему:
        self.driver.find_element(*PageLocators.CHEAK_BOX_BLACK_PEARL).click() 

        #Найти и заполнить поле "Коментарий для курьера":        
        self.driver.find_element(*PageLocators.COMMENT).send_keys('Не звонить в домофон')

        #Кликнуть по кнопке "Заказать" и ожидаем окно подтверждения заказа:
        self.driver.find_element(*PageLocators.ORDER_CONFIRM_BTN).click()        
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(PageLocators.ORDER_CONFIRM))

        #Найти кнопку "Да" и кликнуть по ней в окне подтверждения заказа и ожидаем окно "Заказ оформлен":        
        self.driver.find_element(*PageLocators.YES_BTN).click()       
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(PageLocators.ORDER_COMPLETED))
                
        #Ждем в окне "Заказ оформлен" появления номера заказа и кликаем на кнопку "Посмотреть статус":
        self.driver.find_element(*PageLocators.STATUS_BTN).click()        
        WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(PageLocators.WATCH_STATUS_BTN))     
        return self.driver.find_element(*PageLocators.WATCH_STATUS_BTN).is_displayed()