from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from ReusableFunctions.CommonFunctions import ComFunctions as cF
from Locators import locators

@Given('Browser launched')
def launch_browser(context):
    options = Options()
    options.add_experimental_option("detach", True)
    context.driver = webdriver.Chrome(options)
    context.driver.maximize_window()
    print("Browser launched")


username_value = "s.dhiman1012-ra8p@force.com"
password_value = "Qasource@123"

url = "https://innovation-flow-1266.my.salesforce.com" 


@when('User provide Credentials and click submit')
def open_page(context):
    cF(context.driver).open_page(url)
    cF(context.driver).input_textfield(locators.username, 10, username_value)
    cF(context.driver).input_textfield(locators.password, 10, password_value)

    cF(context.driver).click(locators.button_login)


@then('User is logged In to SFDC')
def user_logged_in(context):
    try:
        element = WebDriverWait(context.driver, 10).until(
            ec.presence_of_element_located((By.XPATH, "//a[contains(@href, 'Account')]"))).text

        assert element == "Accounts"
        context.driver.close()
    except:
        print("Login failed")

        context.driver.close()
