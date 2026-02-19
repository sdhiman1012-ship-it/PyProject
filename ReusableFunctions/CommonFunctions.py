from selenium.common import NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class ComFunctions:

    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def tear_down(self):
        self.driver.quit()

    def input_textfield(self, locator, timeout, input_text):
        try:
            WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable((list(locator.keys())[0], list(locator.values())[0]))).send_keys(input_text)
        except NoSuchElementException as e:
            print(e)
            return False
        return True

        # self.driver.find_element(list(locator.keys())[0], list(locator.values())[0]).send_keys(input_text)

    def click(self, locator):
        self.driver.find_element(list(locator.keys())[0], list(locator.values())[0]).click()

    def click_with_wait(self, locator, timeout):
        try:
            WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable((list(locator.keys())[0], list(locator.values())[0]))).click()
        except NoSuchElementException as e:
            print(e)
            return False
        return True

    def wait_till_element_is_present(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                ec.presence_of_element_located((list(locator.keys())[0], list(locator.values())[0])))
        except NoSuchElementException as e:
            print(e)
            return False
        return True

    def text_inside_element(self, locator, timeout, text):
        try:
            WebDriverWait(self.driver, timeout, text).until(
                ec.text_to_be_present_in_element((list(locator.keys())[0], list(locator.values())[0]), text_=text))
        except NoSuchElementException as e:
            print(e)
            return False
        return True

    def wait_till_element_is_disappeared(self, locator, timeout=10):
        flag = False
        try:
            element = WebDriverWait(self.driver, timeout).until(
                ec.invisibility_of_element((list(locator.keys())[0], list(locator.values())[0])))
            flag = True
        except Exception as e:
            print(f"Exception occurred while locating the element presence: {e}")
            return flag

    def wait_till_element_clickable(self, locator, timeout=10):
        flag = False
        try:
            element = WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable((list(locator.keys())[0], list(locator.values())[0])))
            flag = True
        except Exception as e:
            print(f"Exception occurred while locating the element presence: {e}")
            return flag

    def new_window_opened(self, timeout):
        WebDriverWait(self.driver, timeout).until(
            ec.new_window_is_opened("none"))

    def alert(self, timeout):
        print("pass")



