from pages.main_page import MainPage

class TestLogoS:

    def test_top_order_btn(self, driver):
        #Создали объект класса и кликаем по кнопке заказать в верхней части сайта:
        main_page = MainPage(driver)        
        main_page.click_top_order_btn()        
        assert main_page.click_btn_samokat(), "Нет перехода на главною страницу"