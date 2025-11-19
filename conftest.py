import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from helpers import Helpers
from locators import *
from utils import generate_name, generate_email, generate_password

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
    except Exception as e:
        print(f"Error with webdriver-manager: {e}")
        driver = webdriver.Chrome(options=chrome_options)
    
    yield driver
    driver.quit()

@pytest.fixture
def helpers():
    """Фикстура для вспомогательных методов"""
    return Helpers

def register_user(driver, name, email, password):
    """Вспомогательная функция для регистрации пользователя"""
    helpers = Helpers()
    
    # Открываем главную страницу
    helpers.open_main_page(driver)
    
    # Кликаем кнопку "Войти в аккаунт"
    login_button = helpers.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
    login_button.click()
    
    # Кликаем ссылку "Зарегистрироваться"
    register_link = helpers.wait_for_clickable(driver, REGISTER_LINK)
    register_link.click()
    
    # Заполняем форму регистрации
    name_input = helpers.wait_for_element(driver, NAME_INPUT_REGISTER)
    name_input.clear()
    name_input.send_keys(name)
    
    email_input = driver.find_element(*EMAIL_INPUT_REGISTER)
    email_input.clear()
    email_input.send_keys(email)
    
    password_input = driver.find_element(*PASSWORD_INPUT_REGISTER)
    password_input.clear()
    password_input.send_keys(password)
    
    # Кликаем кнопку "Зарегистрироваться"
    register_button = driver.find_element(*REGISTER_BUTTON)
    register_button.click()
    
    return email, password

@pytest.fixture
def registered_user(driver):
    """Фикстура для зарегистрированного пользователя"""
    name = generate_name()
    email = generate_email("99")
    password = generate_password(6)
    
    return register_user(driver, name, email, password)