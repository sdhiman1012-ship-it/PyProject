from behave import *
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from ReusableFunctions.CommonFunctions import ComFunctions as cF
import Locators.locators as locators
from faker import Faker
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import StaleElementReferenceException
from ReusableFunctions.Names import *


ac_page = "//*[contains(text(),'Accounts') and @class ='slds-var-p-right_x-small']"
'acc_name = generate_account_name()'
fake = Faker()
acc_name = fake.name_male()


@When('Navigate to Account page')
def click_on_account_tab(context):
    WebDriverWait(context.driver, 20).until(
        ec.element_to_be_clickable((By.XPATH, "//a[@href= '/lightning/o/Account/home']")))

    context.driver.execute_script("arguments[0].click();", context.driver.find_element(
        By.XPATH, "//a[@href= '/lightning/o/Account/home']"))

    cF(context.driver).wait_till_element_is_present(locators.account_page)


@Then('Click on create new')
def click_new_account(context):
    cF(context.driver).wait_till_element_clickable(locators.new_account)
    cF(context.driver).click(locators.new_account)
    cF(context.driver).wait_till_element_is_present(locators.account_page_verification)


@step('Enter details and click save')
def enter_account_details(context):
    cF(context.driver).wait_till_element_clickable(locators.account_name)
    cF(context.driver).input_textfield(locators.account_name, 10, acc_name)
    cF(context.driver).input_textfield(locators.Billing_Street, 10, fake.street_address())
    cF(context.driver).input_textfield(locators.city, 10, fake.city())
    cF(context.driver).input_textfield(locators.zip_code, 10, fake.postcode())
    cF(context.driver).input_textfield(locators.state, 10, fake.state())
    cF(context.driver).input_textfield(locators.country, 10, fake.country())

    cF(context.driver).click_with_wait(locators.save_button, 10)


@Then('Account is created')
def step_impl(context):
    if ec.title_contains(locators.duplicates) == 'True':
        cF(context.driver).click_with_wait(locators.save_button, 10)
    else:
        done = WebDriverWait(context.driver, 20).until(ec.presence_of_element_located(
            (By.XPATH, "//lightning-formatted-text")))

        assert done.text == acc_name
