import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.mark.smoke
def test_sortTable(browserInstance):
    driver = browserInstance

    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

    # click on column header
    driver.find_element(By.LINK_TEXT, "Top Deals").click()
    windowsOpened = driver.window_handles
    driver.switch_to.window(windowsOpened[1])

    driver.find_element(By.XPATH, "//span[@class='sort-icon sort-descending']").click()
    veggieList = driver.find_elements(By.XPATH, "//tr/td[1]")
    appSortedList = []
    for veggy in veggieList:
        appSortedList.append(veggy.text)
    originalappSortedList = appSortedList.copy()
    print(originalappSortedList)

    appSortedList.sort()

    assert appSortedList == originalappSortedList