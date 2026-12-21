import pytest
from pages.main_page import MainPage
from data import FAQ_DATA

class TestQuestion:
    @pytest.mark.parametrize("item_id, answer_text", FAQ_DATA)
    
    def test_question(self, driver, item_id, answer_text):
        main_page = MainPage(driver)
        main_page.click_question(item_id)
        actual_text = main_page.get_answer(item_id)
        assert actual_text in answer_text