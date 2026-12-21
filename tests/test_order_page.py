from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.page_rent import RentPage
from helpers import generate_user_data

class TestOrderPage:

    def test_top_order_btn(self, driver):
        user_data = generate_user_data('Валентин', 'Самокатов', 'улица Куралесова 36', 'Римская')

        #Создали объект класса и кликаем по кнопке заказать в верхней части сайта:
        main_page = MainPage(driver)        
        main_page.click_top_order_btn()

        #Создаем объект другого класса и ввели данные пользователя и ожидаем перехода на страницу аренды: 
        order_page = OrderPage(driver)
        order_page.order_form(user_data)

        #Создаем объект другого класса, заполняем вторую форму заказа и ожидаем получение статуса заказа:
        rent_page = RentPage(driver)       
        rent_page.rent_form_page()
        assert rent_page.confirm_order()

    def test_bottom_order_btn(self, driver):
        user_data = generate_user_data('Виктор', 'Скутеров', 'улица Ленина 10', 'Черкизовская')
    
        #Создали объект класса и кликаем по кнопке заказать в верхней части сайта:
        main_page = MainPage(driver)        
        main_page.click_bottom_order_btn()
    
        #Создаем объект другого класса и ввели данные пользователя и ожидаем перехода на страницу аренды: 
        order_page = OrderPage(driver)
        order_page.order_form(user_data)  
    
        #Создаем объект другого класса, заполняем вторую форму заказа и ожидаем получение статуса заказа:
        rent_page = RentPage(driver)                
        rent_page.rent_form_page()
        assert rent_page.confirm_order(), "Нет информации о заказе"
                