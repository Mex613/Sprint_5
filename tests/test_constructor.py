from data.urls import MAIN_PAGE
from data.locators import Locators


class TestConstructor:

    def test_open_buns_section(self, driver):

        driver.get(MAIN_PAGE)

        buns_tab = driver.find_element(*Locators.BUNS_SECTION)

        driver.execute_script("arguments[0].scrollIntoView();", buns_tab)
        driver.execute_script("arguments[0].click();", buns_tab)

        active = driver.find_element(
            *Locators.BUNS_ACTIVE_TAB
        )

        assert "current" in active.get_attribute("class")

    def test_open_sauces_section(self, driver):

        driver.get(MAIN_PAGE)

        driver.find_element(
            *Locators.SAUCES_SECTION
        ).click()

        assert driver.find_element(
            *Locators.SAUCES_SECTION
        ).is_displayed()

    def test_open_fillings_section(self, driver):

        driver.get(MAIN_PAGE)

        driver.find_element(
            *Locators.FILLINGS_SECTION
        ).click()

        assert driver.find_element(
            *Locators.FILLINGS_SECTION
        ).is_displayed()