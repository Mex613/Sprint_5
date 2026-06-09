from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.urls import REGISTER_PAGE
from data.locators import Locators
from data.generators import generate_email, generate_password


class TestRegistration:

    def test_success_registration(self, driver):

        driver.get(REGISTER_PAGE)

        driver.find_element(
            *Locators.NAME_INPUT
        ).send_keys('Test')

        driver.find_element(
            *Locators.EMAIL_INPUT
        ).send_keys(generate_email())

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(generate_password())

        driver.find_element(
            *Locators.REGISTER_BUTTON
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains('/login')
        )

        assert '/login' in driver.current_url

    def test_registration_invalid_password(self, driver):

        driver.get(REGISTER_PAGE)

        driver.find_element(
            *Locators.NAME_INPUT
        ).send_keys('Test')

        driver.find_element(
            *Locators.EMAIL_INPUT
        ).send_keys(generate_email())

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys('12345')

        driver.find_element(
            *Locators.REGISTER_BUTTON
        ).click()

        error_text = driver.find_element(
            *Locators.INVALID_PASSWORD_TEXT
        ).text

        assert error_text == 'Некорректный пароль'