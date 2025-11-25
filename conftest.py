import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from helpers import Helpers
from locators import *

# Данные существующего пользователя для тестов
EXISTING_USER = {
    "name": "Саша",
    "email": "Alex_Ivanova_5_378@ya.ru",
    "password": "Allok@"
}

@pytest.fixture
def driver():
    """Фикстура для инициализации и закрытия браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
    except Exception:
        driver = webdriver.Chrome(options=chrome_options)
    
    yield driver
 
    # Выходим из аккаунта перед закрытием браузера
    try:
        helpers = Helpers(driver)
        if helpers.is_user_logged_in():
            helpers.logout_user()
    except:
        pass
    
    driver.quit()

@pytest.fixture
def helpers(driver):
    """Фикстура для хелпера"""
    return Helpers(driver)

@pytest.fixture
def existing_user():
    """Фикстура для существующего пользователя"""
    return EXISTING_USER

@pytest.fixture
def registered_user(driver, helpers, existing_user):
    """Фикстура для зарегистрированного и разлогиненного пользователя"""
    # Убеждаемся, что пользователь разлогинен
    helpers.logout_user()
    
    return existing_user

@pytest.fixture
def user_credentials():
    """Фикстура для генерации тестовых данных пользователя"""
    from utils import generate_name, generate_email, generate_password
    
    name = generate_name()
    email = generate_email("99")
    password = generate_password(6)
    
    return name, email, password

