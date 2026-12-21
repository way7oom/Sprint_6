from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click(self, locator):
        self.driver.find_element(*locator).click()

    def scroll_page(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def click_js(self, element):        
        self.driver.execute_script("arguments[0].click();", element)

    def wait_visible(self, locator):
        return WebDriverWait(self.driver,25).until(expected_conditions.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
            return WebDriverWait(self.driver,25).until(expected_conditions.element_to_be_clickable(locator))
    
    def switch_window(self):
         self.driver.switch_to.window(self.driver.window_handles[1])

    def wait_url(self, text):
        WebDriverWait(self.driver, 15).until(expected_conditions.url_contains(text))

    def current_url(self):
        return self.driver.current_url
        
