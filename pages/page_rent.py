from locators.rent_page_locators import RentPageLocators 
from pages.base_page import BasePage

class RentPage(BasePage):

    def rent_form_page(self):
        #Найти поле "Когда привезти самокат" и ввести дату доставки:
        self.find_element(RentPageLocators.DATA_DELIVERY).send_keys('04.09.2026')
        self.wait_visible(RentPageLocators.CALENDAR_DAY).click()

        #Найти поле "Срок аренды", кликнуть по нему и в выпадющем списке выбрать количество дней аренды: 
        self.click(RentPageLocators.LEASE_TERM)
        self.wait_visible(RentPageLocators.LIST_DAYS)
        self.click(RentPageLocators.RENTAL_DAYS)        

        #Найти чек-бокс "Черный жемчуг" и кликнуть по нему:
        self.click(RentPageLocators.CHEAK_BOX_BLACK_PEARL) 

        #Найти и заполнить поле "Коментарий для курьера":        
        self.find_element(RentPageLocators.COMMENT).send_keys('Не звонить в домофон')

        #Кликнуть по кнопке "Заказать" и ожидаем окно подтверждения заказа:
        self.click(RentPageLocators.ORDER_CONFIRM_BTN)        
        self.wait_visible(RentPageLocators.ORDER_CONFIRM)

    def confirm_order(self):

        #Найти кнопку "Да" и кликнуть по ней в окне подтверждения заказа и ожидаем окно "Заказ оформлен":        
        self.click(RentPageLocators.YES_BTN)       
        self.wait_visible(RentPageLocators.ORDER_COMPLETED)
                
        #Ждем в окне "Заказ оформлен" появления номера заказа и кликаем на кнопку "Посмотреть статус":
        self.click(RentPageLocators.STATUS_BTN)        
        self.wait_visible(RentPageLocators.WATCH_STATUS_BTN)  
        return self.find_element(RentPageLocators.WATCH_STATUS_BTN).is_displayed()