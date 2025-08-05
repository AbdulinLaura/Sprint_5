from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import data
from locators import AllLocators


class TestLogout:

    def test_logout_success(self, driver):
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

        # Нажимаем "Выйти"
        driver.find_element(*AllLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(AllLocators.USER_NAME))
        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(AllLocators.USER_AVATAR))

        # Проверка, что вместо имени и аватара появилась кнопка "Вход и регистрация"
        login_button = driver.find_element(*AllLocators.LOGIN_REG_BUTTON)
        assert login_button.is_displayed(), "Кнопка 'Вход и регистрация' не отображается после выхода"
