from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.urls import MAIN_PAGE, REGISTER_PAGE, FORGOT_PASSWORD_PAGE
from data.locators import Locators
from data.user_data import EMAIL, PASSWORD


class TestLogin:

    def test_login_from_main_page(self, driver):

        driver.get(MAIN_PAGE)

        driver.find_element(*Locators.LOGIN_TO_ACCOUNT_BUTTON).click()

        driver.find_element(*Locators.EMAIL_INPUT).send_keys(EMAIL)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)
        )

        assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()


    def test_login_from_personal_account_button(self, driver):

        driver.get(MAIN_PAGE)

        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()

        driver.find_element(*Locators.EMAIL_INPUT).send_keys(EMAIL)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)
        )

        assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()


    def test_login_from_register_form(self, driver):

        driver.get(REGISTER_PAGE)

        driver.find_element(*Locators.LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.LOGIN_BUTTON)
        )

        driver.find_element(*Locators.EMAIL_INPUT).send_keys(EMAIL)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)
        )

        assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()


    def test_login_from_forgot_password_form(self, driver):

        driver.get(FORGOT_PASSWORD_PAGE)

        driver.find_element(*Locators.LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.LOGIN_BUTTON)
        )

        driver.find_element(*Locators.EMAIL_INPUT).send_keys(EMAIL)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON)
        )

        assert driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).is_displayed()
        