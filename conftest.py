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
    except Exception:
        driver = webdriver.Chrome(options=chrome_options)
    
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def test_user_credentials():
    """Фикстура для одного тестового пользователя на все тесты"""
    name = generate_name()
    email = generate_email("99")
    password = generate_password(6)
    
    return name, email, password

@pytest.fixture
def registered_user(driver, test_user_credentials):
    """Фикстура для зарегистрированного пользователя"""
    name, email, password = test_user_credentials
    
    # Регистрируем пользователя
    Helpers.open_main_page(driver)
    try:
        driver.find_element(*ORDER_BUTTON)
        return
    except:
        pass
    
    login_button = Helpers.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
    login_button.click()
    
    register_link = Helpers.wait_for_clickable(driver, REGISTER_LINK)
    register_link.click()
    
    name_input = Helpers.wait_for_element(driver, NAME_INPUT_REGISTER)
    name_input.clear()
    name_input.send_keys(name)
    
    email_input = driver.find_element(*EMAIL_INPUT_REGISTER)
    email_input.clear()
    email_input.send_keys(email)
    
    password_input = driver.find_element(*PASSWORD_INPUT_REGISTER)
    password_input.clear()
    password_input.send_keys(password)
    
    register_button = driver.find_element(*REGISTER_BUTTON)
    register_button.click()
    
    # Ждем завершения регистрации
    Helpers.wait_for_element(driver, LOGIN_PAGE_TITLE)