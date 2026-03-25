from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import BASE_URL

class LoginPage(BasePage):
    
    URL = BASE_URL

    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_btn = (By.ID, "login-button")
    error_msg = (By.CLASS_NAME, "error-message-container")

    def open(self):
        super().open(self.URL)

    def login(self, user, pwd):
        self.enter_text(self.username, user)
        self.enter_text(self.password, pwd)
        self.click(self.login_btn)

    def get_error_message(self):
        return self.find(self.error_msg).text