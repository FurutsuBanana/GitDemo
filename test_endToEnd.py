import json

import pytest
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects import shopPage
from pageObjects.loginPage import LoginPage
from pageObjects.shopPage import ShopPage
testDataPath = './Data/testEndToEnd.json'
with open(testDataPath) as f:
    testData = json.load(f)
    dataList = testData["data"]


@pytest.mark.parametrize("testListItem", dataList)
def test_end2end(browserInstance, testListItem):
    driver = browserInstance

    loginPage = LoginPage(driver)
    shopPage = loginPage.login(testListItem["userEmail"], testListItem["userPassword"])
    shopPage.add_product_to_cart(testListItem["productName"])
    shopPage.go_to_cart()
    checkConfirmation = shopPage.check_out_cart()
    checkConfirmation.enter_delivery_address("India")
    checkConfirmation.validate_order()







