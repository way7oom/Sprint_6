from selenium.webdriver.common.by import By

class MainPageLocators:
    
#Переход на страницы:    
    TOP_ORDER_BTN = (By.XPATH, "(//button[text()='Заказать'])[1]") #Кнопка "Заказать" вверху страницы
    ORDER_BOTTOM_BTN = (By.XPATH, "(//button[text()='Заказать'])[2]") #Кнопка "Заказать" внизу страницы 
    
#Раздел с вопросами и ответами о важном:
    QUESTION = (By.ID, 'accordion__heading-{}')
    ANSWER = (By.ID, 'accordion__panel-{}')

#Логотипы:
    LOGO_YANDEX = (By.XPATH, "//a[@href='//yandex.ru']") #Логотип "Яндекс"
    LOGO_SCOOTER = (By.XPATH, "//a[@href='/']") #Логотип "Самокат"
    
#Убрать Cookies:  
    COOKIES_BTN = (By.XPATH, "//button[text()='да все привыкли']")
    