from behave import *
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from ReusableFunctions.CommonFunctions import ComFunctions as cF
from ReusableFunctions.Names import*
from Locators import locators
contact_name = generate_contact_name()
email = generate_email()


@When('Click on New Contact button under Account')
def click_on_contact_tab(context):
    'cF(context.driver).click_with_wait(locators.contact, 10)'
    'cF(context.driver).click(locators.contact)'
    cF(context.driver).click(locators.create_new_contact)
    cF(context.driver).wait_till_element_is_present(locators.contact_page_verification, 10)


@Step('Provide all required details')
def enter_details(context):
    # cF(context.driver).wait_till_element_clickable(locators.contact_last_name, 20)

    cF(context.driver).input_textfield(locators.contact_last_name, 10, contact_name)

    element = WebDriverWait(context.driver, 15).until(ec.element_to_be_clickable(
        (By.XPATH, "//input[@inputmode='email']")))
    element.send_keys(email)

    # cF(context.driver).input_textfield(locators.email, 10, email_id)


@Step('Click on save button')
def click_save(context):
    cF(context.driver).click(locators.save_contact)


@Then('Contact is created')
def verify_contact_creation(context):
    cF(context.driver).wait_till_element_is_present(locators.contact_verification_name)
    context.driver.quit()


