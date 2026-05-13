from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class PurchasePage:
    def __init__(self, driver):
        self.driver = driver
        self.country_option = (By.ID, "country")
        self.country_input = (By.LINK_TEXT, "India")
        self.checkbox = (By.CSS_SELECTOR, "div[class*='checkbox-primary']")
        self.submit_button = (By.XPATH, "//input[@type='submit']")
        self.success_msg = (By.CSS_SELECTOR, "div[class*='alert-success']")


    def enter_delivery_address(self, countryName):
        self.driver.find_element(*self.country_option).send_keys("ind")
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.country_input)).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element().click(self.submit_button)

    def validate_order(self):
        successText = self.driver.find_element(self.success_msg).text
        assert 'Success! Thank you! ' in successText
