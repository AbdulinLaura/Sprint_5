Sprint_5: Автоматизация тестирования веб-платформы

Описание

Проект содержит набор автотестов, реализованных на Python с использованием `pytest` и `selenium`.  
Тестируется веб-приложение qa-desk.stand.praktikum-services.ru, включая сценарии:

- Регистрация нового пользователя
- Регистрация уже существующего пользователя
- Login пользователя
- Logout пользователя
- Регистрация пользователя c email не по маске  *******@*******.***
- Создание объявления неавторизованным пользователем
- Создание объявления авторизованным пользователем

Стек технологий

- Python 3.10+
- Selenium WebDriver
- Pytest
- Faker (для генерации данных)
- PyCharm (как среда разработки)


Структура проекта

Sprint_5/
├── tests/ # Тесты
│ ├── test_user_login_success.py
│ ├── test_user_registration_success.py
│ ├── test_user_logout_success.py
│ ├── test_authorized_user_can_create_add.py
│ └── test_post_add_requires_authentication.py
├── locators.py # Локаторы элементов
├── data.py # Тестовые данные (email, пароль и пр.)
├── helpers.py # Вспомогательные функции
├── conftest.py # Фикстуры pytest
├── README.md # Описание проекта
