from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.urls import MAIN_PAGE, PROFILE_PAGE
from data.locators import Locators
from data.user_data import EMAIL, PASSWORD


class TestProfile:

    def test_open_personal_account(self, driver):

        driver.get(MAIN_PAGE)

        driver.find_element(
            *Locators.LOGIN_TO_ACCOUNT_BUTTON
        ).click()

        driver.find_element(
            *Locators.EMAIL_INPUT
        ).send_keys(EMAIL)

        driver.find_element(
            *Locators.PASSWORD_INPUT
        ).send_keys(PASSWORD)

        driver.find_element(
            *Locators.LOGIN_BUTTON
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                Locators.PERSONAL_ACCOUNT_BUTTON
            )
        )

        driver.find_element(
            *Locators.PERSONAL_ACCOUNT_BUTTON
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains('/account/profile')
        )

        assert PROFILE_PAGE in driver.current_url