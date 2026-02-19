from steps import xlrd

from Accounts import *

ac_page = "//*[contains(text(),'Accounts') and @class ='slds-var-p-right_x-small']"

workbook = xlrd.open_workbook('book2.xls')
sheet = workbook.sheet_by_name('Sheet1')


@Then('Enter inputs from excel and click save')
def navigate_account_tab(context):
    # ignored_exceptions = (NoSuchElementException, StaleElementReferenceException,)
    for row in range(1, 6):
        acc_name = sheet.cell_value(row, 0)
        # Suppose your URLs are in column 5, rows 2 to 30
        element = WebDriverWait(context.driver, 20, 1).until(
            ec.element_to_be_clickable(
                (By.XPATH, "//input[@name ='Name' and @class ='slds-input']")))
        element.send_keys(acc_name)

        sv_btn = WebDriverWait(context.driver, 30, 1).until(
            ec.element_to_be_clickable((By.XPATH, "//*[@name ='SaveEdit']")))

        sv_btn.click()
        # context.driver.refresh()
        # context.driver.implicitly_wait(10)
        done = WebDriverWait(context.driver, 20, 1).until(
            ec.presence_of_element_located(
                (By.XPATH, "//lightning-formatted-text")))
        assert done.text == acc_name
        if row == 5:
            cF(context.driver).tear_down()
        else:
            click_on_account_tab(context)
            context.driver.refresh()
            click_new_account(context)


