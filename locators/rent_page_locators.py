from selenium.webdriver.common.by import By

class RentPageLocators:

#Кнопка на странице аренды:
    ORDER_CONFIRM_BTN = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")    
    
#Окна успешного заказа:
    ORDER_CONFIRM = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ?')]") #Маркер успешного перехода на окно подтверждения заказа
    YES_BTN = (By.XPATH, "//button[contains(text(), 'Да')]") #Кнопка "Да"    
    ORDER_COMPLETED = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]") #Маркер успешного перехода на окно "Заказ оформлен"

#Страница информации и статуса о заказе:    
    STATUS_BTN = (By.XPATH, "//button[contains(text(), 'Посмотреть статус')]") #Кнопка "Посмотреть статус"
    WATCH_STATUS_BTN = (By.XPATH, "//button[contains(text(), 'Посмотреть')]") #Кнопка "Посмотреть статус" Маркер успешного перехода на страницу инфо о заказе
    
#Поля cтраницы "Про аренду"
    DATA_DELIVERY = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") #Поле "Когда привезти самокат"
    CALENDAR_DAY = (By.XPATH, "//div[contains(@aria-label, 'Choose пятница, 4-е сентября 2026 г.')]")
    LEASE_TERM = (By.CLASS_NAME, "Dropdown-placeholder") #Поле "Срок аренды"
    LIST_DAYS = (By.CLASS_NAME, "Dropdown-menu") #Выпадающий список дней аренды"
    RENTAL_DAYS = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text() = 'пятеро суток']") #Выбор срока аренды
    CHEAK_BOX_BLACK_PEARL = (By.ID, 'black') #Чек-бокс "Черный жемчуг" 
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']") #Поле "Комментарий для курьера"
