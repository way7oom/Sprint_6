from pages.main_page import MainPage
from locators.page_locators import PageLocators

class TestLogoYa:
    def test_logo_ya(self, driver):
        main_page = MainPage(driver)        
        main_page.click_btn_ya()        
        
        assert PageLocators.YA_DZEN in driver.current_url, "Нет перехода на страницу DZEN"
