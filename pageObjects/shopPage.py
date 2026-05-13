from selenium.webdriver.common.by import By

from pageObjects.purchasePage import PurchasePage
from utils.browserUtils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shopLink = (By.LINK_TEXT, "Shop")
        self.productCards = (By.XPATH, "//div[@class='card h-100']")
        self.checkoutButton = (By.CSS_SELECTOR, "a[class*='btn-primary']")
        self.checkoutCartButton = (By.CSS_SELECTOR, "button[class*='btn-success']")


    def add_product_to_cart(self,product_name):

        self.driver.find_element(*self.shopLink).click()

        productList = self.driver.find_elements(*self.productCards)
        for product in productList:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        self.driver.find_element(*self.checkoutButton).click()

    def check_out_cart(self):
        self.driver.find_element(*self.checkoutCartButton).click()
        checkout_confirmation = PurchasePage(self.driver)
        return checkout_confirmation