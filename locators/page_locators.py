from selenium.webdriver.common.by import By


class PageLocators:
    YA_SCOOTER_URL = "https://qa-scooter.praktikum-services.ru/" #Переход на сайт
    YA_DZEN = "https://dzen.ru/?yredirect=true"


    #Кнопки 
    TOP_ORDER_BTN = (By.XPATH, "(//button[text()='Заказать'])[1]") #Кнопка "Заказать" вверху страницы
    ORDER_BOTTOM_BTN = (By.XPATH, "(//button[text()='Заказать'])[2]") #Кнопка "Заказать" внизу страницы 
    ORDER_CONFIRM_BTN = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")

    #Логотипы
    LOGO_YANDEX = (By.XPATH, "//a[@href='//yandex.ru']") #Логотип "Яндекс"
    LOGO_SCOOTER = (By.XPATH, "//a[@href='/']") #Логотип "Самокат"  

    #Раздел с вопросами и ответами о важном:
    QUESTION = (By.ID, 'accordion__heading-{}')
    ANSWER = (By.ID, 'accordion__panel-{}')

    #Поля формы для заказа:
    NAME = (By.XPATH, "//input[@placeholder='* Имя']") #Плейсхолдер поля "*Имя"
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']") #Плейсхолдер поля "*Фамилия"
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']") #Плейсхолдер поля "*Адрес"
    METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']") #Плейсхолдер поля "*Станция метро"
    LIST_STATION = (By.XPATH, "//div[@class = 'select-search__select']") #Выпадающий список станций метро 
    
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']") #Плейсхолдер поля "*Телефон"  
    NEXT_BTN = (By.XPATH, "//button[text()='Далее']") #Кнопка "Далее"

    #Переход на страницы
    PAGE_ORDER = (By.XPATH, "//div[contains(text(), 'Для кого самокат')]") #Маркер успешного перехода на страницу "Для кого самокат"

    #Страница "Про аренду"
    DATA_DELIVERY = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") #Поле "Когда привезти самокат"
    CALENDAR_DAY = (By.XPATH, "//div[contains(@aria-label, 'Choose пятница, 4-е сентября 2026 г.')]")
    LEASE_TERM = (By.CLASS_NAME, "Dropdown-placeholder") #Поле "Срок аренды"
    LIST_DAYS = (By.CLASS_NAME, "Dropdown-menu") #Выпадающий список дней аренды"
    RENTAL_DAYS = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text() = 'пятеро суток']") #Выбор срока аренды

    CHEAK_BOX_BLACK_PEARL = (By.ID, 'black') #Чек-бокс "Черный жемчуг" 
    CHEAK_BOX_GRAY_DESPAIR = (By.ID, 'grey') #Чек-бокс "Cерая безысходность" 
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']") #Поле "Комментарий для курьера"

    #Окно подтверждения заказа:
    ORDER_CONFIRM = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ?')]") #Маркер успешного перехода на окно подтверждения заказа
    YES_BTN = (By.XPATH, "//button[contains(text(), 'Да')]") #Кнопка "Да"    
    ORDER_COMPLETED = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]") #Маркер успешного перехода на окно "Заказ оформлен"
    STATUS_BTN = (By.XPATH, "//button[contains(text(), 'Посмотреть статус')]") #Кнопка "Посмотреть статус"
    WATCH_STATUS_BTN = (By.XPATH, "//button[contains(text(), 'Посмотреть')]") #Кнопка "Посмотреть статус" Маркер успешного перехода на страницу инфо о заказе
    