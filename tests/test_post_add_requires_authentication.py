from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import data
from locators import AllLocators


class TestPostAddRequiresAuthentication:

    def test_post_add_access_control(self, driver):
        driver.get(data.url)

        driver.find_element(*AllLocators.POST_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.LOGIN_BUTTON))

        auth_modal_title = "Чтобы разместить объявление, авторизуйтесь"

        modal_title_element = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(AllLocators.MODAL_TITLE)
        )
        actual_title = modal_title_element.text

        assert auth_modal_title in actual_title
