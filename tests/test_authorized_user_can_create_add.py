from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import data
from locators import AllLocators
import faker
import random

fake = faker.Faker()


class TestCreateAdWhenAuthorized:

    def test_create_ad_as_authorized_user(self, driver):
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

        # Нажать на "Разместить объявления"
        driver.find_element(*AllLocators.POST_BUTTON).click()

        # Поместить значения в поля
        card_name = fake.name()
        card_description = fake.address()
        card_price = random.randrange(1, 9999)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AllLocators.NAME_INPUT)).send_keys(card_name)
        driver.find_element(*AllLocators.DESCRIPTION_INPUT).send_keys(card_description)
        driver.find_element(*AllLocators.COST_INPUT).send_keys(card_price)

        # Выбрать значение из dropdown Категории

        driver.find_element(*AllLocators.CATEGORY_DROPDOWN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.CATEGORY_OPTION_KNIGI)).click()

        # Выбрать значение из dropdown Город
        driver.find_element(*AllLocators.CITY_DROPDOWN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AllLocators.CITY_OPTION_MOSCOW)).click()

        # Выбрать ридиобаттон
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(AllLocators.CONDITION_RADIO_BUTTONS)).click()

        # Нажать на Опубликовать
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(AllLocators.SUBMIT_BUTTON)).click()
        # Подтвердить, что кнопка исчезла (форма закрыта)
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located(AllLocators.SUBMIT_BUTTON)
        )

        # Явно нажать на аватар (перейти в профиль)
        avatar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(AllLocators.USER_AVATAR)
        )
        driver.execute_script("arguments[0].click();", avatar)

        pag_elem = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AllLocators.PAGINATION))

        parts = pag_elem.text.split(" из ")
        total_page_count = int(parts[1])

        found = False
        for i in range(total_page_count):
            lis = driver.find_elements(*AllLocators.CARD_POST_ABOUT)
            for card in lis:
                if card_name in card.text:
                    found = True
                    break

            if found:
                break

            old_first_card_text = lis[0].text.strip()

            # Кликаем по стрелке
            arrow_right = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable(AllLocators.BUTTON_RIGHT)
            )
            driver.execute_script("arguments[0].click();", arrow_right)

            # Ждём, пока первая карточка изменится (DOM обновлён)
            WebDriverWait(driver, 10).until(
                lambda d: d.find_elements(*AllLocators.CARD_POST_ABOUT)
                          and d.find_elements(*AllLocators.CARD_POST_ABOUT)[0].text.strip() != old_first_card_text
            )

        assert found, f"Post with name = {card_name} has not been found"
