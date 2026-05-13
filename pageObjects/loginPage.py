from selenium.webdriver.common.by import By

from pageObjects.shopPage import ShopPage
from utils.browserUtils import BrowserUtils


class LoginPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.signInBtn = (By.ID, "signInBtn")


    def login(self, userName, passWord):
        self.driver.find_element(*self.username_input).send_keys(userName) #*self slits tuple into arguments
        self.driver.find_element(*self.password_input).send_keys(passWord)
        self.driver.find_element(*self.signInBtn).click()
        shopPage = ShopPage(self.driver)
        return shopPage
