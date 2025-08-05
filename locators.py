from selenium.webdriver.common.by import By
class AllLocators:
    #Кнопки
    LOGIN_REG_BUTTON = (By.XPATH,"//button[contains(text(), 'Вход и регистрация')]")
    NO_ACCOUNT_BUTTON = (By.XPATH,"//button[contains(text(), 'Нет аккаунта')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH,"//button[contains(text(), 'Создать аккаунт')]")
    LOGIN_BUTTON = (By.XPATH,"//button[contains(text(), 'Войти')]")
    LOGOUT_BUTTON = (By.XPATH,"//button[contains(text(), 'Выйти')]")
    POST_BUTTON = (By.XPATH,"//button[contains(text(), 'Разместить объявление')]")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Опубликовать')]")

    #Поля регистрации
    EMAIL = (By.XPATH, "//input[@name='email']")
    PASSWORD = (By.XPATH, "//input[@name='password']")
    REG_PASSWORD_REPEAT_INPUT = (By.XPATH, "//input[@name='submitPassword']")

    #Поля для размещения объявления

    NAME_INPUT = (By.XPATH, "//input[@placeholder='Название']")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    COST_INPUT = (By.XPATH, "//input[@placeholder='Стоимость']")
    CATEGORY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='category']/following-sibling::button[contains(@class, 'dropDownMenu_arrowDown')]")
    CATEGORY_OPTION_KNIGI = (By.XPATH, "//div[contains(@class, 'dropDownMenu_option')]//span[text()='Книги']")
    CITY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='city']/following-sibling::button[contains(@class, 'dropDownMenu_arrowDown')]")
    CITY_OPTION_MOSCOW = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn')]//span[text()='Москва']")
    CONDITION_RADIO_BUTTONS = (By.XPATH, "//input[@type='radio' and @name='condition' and @value='Б/У']/../div")

    # Проверка ошибок
    EMAIL_ERROR = (By.XPATH, "//span[contains(text(), 'Ошибка')]")
    RED_EMAIL = (By.XPATH, "//input[@name='email']/parent::div[contains(@class, 'input_inputError__')]")
    RED_PASW = (By.XPATH, "//input[@name='password']/parent::div[contains(@class, 'input_inputError__')]")
    RED_REPEAT_PASW = (By.XPATH, "//input[@name='submitPassword']/parent::div[contains(@class, 'input_inputError__')]")
    MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление')]")

    #Навигация и проверка
    USER_NAME = (By.XPATH, "//h3[contains(text(), 'User.')]")
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")


   # Массив объявлений:
    CARD_POST = (By.XPATH, "//div[contains(@class, 'card')]")
    CARD_POST_ABOUT = (By.XPATH, "//div[contains(@class, 'card')]//div[contains(@class, 'about')]//h2")
    CARD_POST_PRICE = (By.XPATH, "//div[contains(@class, 'card')]//div[contains(@class, 'price')]")
    BUTTON_RIGHT = (By.XPATH, "//button[contains(@class, 'arrowButton--right')]")
    LAST_CARD = (By.XPATH, "//div[contains(@class, 'card')][last()]")
    PAGINATION = (By.XPATH, "//p[contains(@class, 'spanGlobal')]")

