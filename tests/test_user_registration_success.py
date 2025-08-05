from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import data
from helpers import open_registration_modal
from locators import AllLocators


class TestRegistrationUser:

    def test_user_registration_success(self, driver):
        driver.get(data.url)
        open_registration_modal(driver)
        # Заполняем поля
        driver.find_element(*AllLocators.EMAIL).send_keys(data.email)
        driver.find_element(*AllLocators.PASSWORD).send_keys(data.password)
        driver.find_element(*AllLocators.REG_PASSWORD_REPEAT_INPUT).send_keys(data.password)

        # Нажимаем "Создать аккаунт"
        driver.find_element(*AllLocators.CREATE_ACCOUNT_BUTTON).click()

        # Ждём появления имени пользователя
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.USER_NAME))

        # Проверяем, что отображаются аватар и имя
        avatar = driver.find_element(*AllLocators.USER_AVATAR)
        name = driver.find_element(*AllLocators.USER_NAME)

        assert avatar.is_displayed(), "Аватар пользователя не отображается"
        assert name.is_displayed(), "Имя пользователя не отображается"

    def test_registration_with_invalid_format(self, driver):
        driver.get(data.url)
        open_registration_modal(driver)

        # Заполняем поля

        driver.find_element(*AllLocators.EMAIL).send_keys(data.email_invalid)
        driver.find_element(*AllLocators.PASSWORD).send_keys(data.password)
        driver.find_element(*AllLocators.REG_PASSWORD_REPEAT_INPUT).send_keys(data.password)

        # Нажимаем "Создать аккаунт"
        driver.find_element(*AllLocators.CREATE_ACCOUNT_BUTTON).click()

        # Ждём появления ошибки
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.EMAIL_ERROR))

        error_email = driver.find_element(*AllLocators.EMAIL_ERROR)
        red_email = driver.find_element(*AllLocators.RED_EMAIL)
        red_pasw = driver.find_element(*AllLocators.RED_PASW)
        red_rep_pasw = driver.find_element(*AllLocators.RED_REPEAT_PASW)

        assert error_email.is_displayed(), "Ошибка не отображается"
        assert red_email.is_displayed(), "Поле email не подсвечено красным"
        assert red_pasw.is_displayed(), "Поле password не подсвечено красным"
        assert red_rep_pasw.is_displayed(), "Поле password_repeate не подсвечено красным"

    def test_registration_with_existing_user(self, driver):
        driver.get(data.url)
        open_registration_modal(driver)

        # Заполняем поля

        driver.find_element(*AllLocators.EMAIL).send_keys(data.email_existing_user)
        driver.find_element(*AllLocators.PASSWORD).send_keys(data.password)
        driver.find_element(*AllLocators.REG_PASSWORD_REPEAT_INPUT).send_keys(data.password)

        # Нажимаем "Создать аккаунт"
        driver.find_element(*AllLocators.CREATE_ACCOUNT_BUTTON).click()

        # Ждём появления ошибки
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.EMAIL_ERROR))

        error_email = driver.find_element(*AllLocators.EMAIL_ERROR)
        red_email = driver.find_element(*AllLocators.RED_EMAIL)
        red_pasw = driver.find_element(*AllLocators.RED_PASW)
        red_rep_pasw = driver.find_element(*AllLocators.RED_REPEAT_PASW)

        assert error_email.is_displayed(), "Ошибка не отображается"
        assert red_email.is_displayed(), "Поле email не подсвечено красным"
        assert red_pasw.is_displayed(), "Поле password не подсвечено красным"
        assert red_rep_pasw.is_displayed(), "Поле password_repeate не подсвечено красным"



