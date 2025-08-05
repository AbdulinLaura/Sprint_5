from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AllLocators


def open_registration_modal(driver):
    """Открывает модальное окно регистрации"""
    driver.find_element(*AllLocators.LOGIN_REG_BUTTON).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.NO_ACCOUNT_BUTTON))

    driver.find_element(*AllLocators.NO_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.EMAIL))


def get_error_fields(self, driver):
    self.error_email = driver.find_element(*AllLocators.EMAIL_ERROR)
    self.red_email = driver.find_element(*AllLocators.RED_EMAIL)
    self.red_pasw = driver.find_element(*AllLocators.RED_PASW)
    self.red_rep_pasw = driver.find_element(*AllLocators.RED_REPEAT_PASW)
