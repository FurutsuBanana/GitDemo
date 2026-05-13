import os

import pytest
from _pytest.outcomes import xfail
from pytest_html import report
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="browser to use")

@pytest.fixture(scope="function")
def browserInstance(request):
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        driver = webdriver.Chrome()
        driver.implicitly_wait(4)

    elif browser_name == "firefox":
        driver = webdriver.Firefox()
        driver.implicitly_wait(4)

    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.implicitly_wait(4)
    yield driver
    driver.close()

