from selenium.webdriver.common.by import By

class OrderPageLocators:

#Кнопки:
    NEXT_BTN = (By.XPATH, "//button[text()='Далее']") #Кнопка "Далее"
    
#Переход на страницу:
    PAGE_ORDER = (By.XPATH, "//div[contains(text(), 'Для кого самокат')]") #Маркер успешного перехода на страницу "Для кого самокат"

 #Поля формы для заказа:
    NAME = (By.XPATH, "//input[@placeholder='* Имя']") #Плейсхолдер поля "*Имя"
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']") #Плейсхолдер поля "*Фамилия"
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']") #Плейсхолдер поля "*Адрес"
    METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']") #Плейсхолдер поля "*Станция метро"
    LIST_STATION = (By.XPATH, "//div[@class = 'select-search__select']") #Выпадающий список станций метро     
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']") #Плейсхолдер поля "*Телефон" 