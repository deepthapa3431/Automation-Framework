from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
    
    def find(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
    
    def click(self, locator):
        self.find(locator).click()

    def enter_text(self, locator, text):
        self.find(locator).send_keys(text)

    def open(self, url):
        self.driver.get(url)