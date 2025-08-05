from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import data
from locators import AllLocators


class TestLogin:

    def test_login_success(self, driver):
        driver.get(data.url)

        driver.find_element(*AllLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.LOGIN_BUTTON))
        # Заполняем поля
        driver.find_element(*AllLocators.EMAIL).send_keys(data.email_existing_user)
        driver.find_element(*AllLocators.PASSWORD).send_keys(data.password)

        # Нажимаем "Войти"
        driver.find_element(*AllLocators.LOGIN_BUTTON).click()

        # Ждём появления имени пользователя
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.USER_NAME))

        # Проверяем, что отображаются аватар и имя
        avatar = driver.find_element(*AllLocators.USER_AVATAR)
        name = driver.find_element(*AllLocators.USER_NAME)

        assert avatar.is_displayed(), "Аватар пользователя не отображается"
        assert name.is_displayed(), "Имя пользователя не отображается"
