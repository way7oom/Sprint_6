from pages.main_page import MainPage

class TestLogoYa:
    def test_logo_ya(self, driver):
        main_page = MainPage(driver)               
        assert main_page.click_btn_ya(), "Нет перехода на страницу DZEN"
