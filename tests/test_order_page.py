from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.page_rent import RentPage
from locators.page_locators import PageLocators

class TestOrderPage:

    def test_top_order_btn(self, driver, user_data_top):

        #Создали объект класса и кликаем по кнопке заказать в верхней части сайта:
        main_page = MainPage(driver)        
        main_page.click_top_order_btn()
        assert driver.find_element(*PageLocators.NEXT_BTN).is_displayed(), "Форма заказа не открылась"

        #Создаем объект другого класса и ввели данные пользователя и ожидаем перехода на страницу аренды: 
        order_page = OrderPage(driver)
        order_page.order_form(user_data_top)
        assert driver.find_element(*PageLocators.ORDER_BOTTOM_BTN).is_displayed(), "Форма аренды не открылась"       

        #Создаем объект другого класса, заполняем вторую форму заказа и ожидаем получение статуса заказа:
        rent_page = RentPage(driver)
        rent_page.rent_form_page()        
        assert driver.find_element(*PageLocators.WATCH_STATUS_BTN).is_displayed(), "Нет информации о заказе"

    def test_bottom_order_btn(self, driver, user_data_bottom):
    
        #Создали объект класса и кликаем по кнопке заказать в верхней части сайта:
        main_page = MainPage(driver)        
        main_page.click_bottom_order_btn()
        assert driver.find_element(*PageLocators.NEXT_BTN).is_displayed(), "Форма заказа не открылась"
    
        #Создаем объект другого класса и ввели данные пользователя и ожидаем перехода на страницу аренды: 
        order_page = OrderPage(driver)
        order_page.order_form(user_data_bottom)
        assert driver.find_element(*PageLocators.ORDER_BOTTOM_BTN).is_displayed(), "Форма аренды не открылась"       
    
        #Создаем объект другого класса, заполняем вторую форму заказа и ожидаем получение статуса заказа:
        rent_page = RentPage(driver)
        rent_page.rent_form_page()        
        assert driver.find_element(*PageLocators.WATCH_STATUS_BTN).is_displayed(), "Нет информации о заказе"
                