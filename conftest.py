import pytest
from selenium import webdriver


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver #дает возможность вернуться в фикстуру и выполнить постусловие
    driver.quit()