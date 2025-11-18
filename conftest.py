import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def driver():
    """Фикстура для инициализации и закрытия браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # chrome_options.add_argument("--headless")  # Закомментируйте для видимого браузера
    
    try:
        # Используем webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
    except Exception as e:
        print(f"Error with webdriver-manager: {e}")
        # Попробуем прямой вызов
        try:
            driver = webdriver.Chrome(options=chrome_options)
        except Exception as e2:
            print(f"Error with direct Chrome: {e2}")
            raise
    
    yield driver
    
    # Закрытие браузера после теста
    driver.quit()

@pytest.fixture
def wait(driver):
    """Фикстура для ожидания элементов"""
    return WebDriverWait(driver, 15)

def register_user(driver, wait, name, email, password):
    """Вспомогательная функция для регистрации пользователя"""
    # Открываем главную страницу
    driver.get("https://stellarburgers.education-services.ru/")
    
    # Ждем загрузки страницы
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
    
    # Кликаем кнопку "Войти в аккаунт"
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
    login_button.click()
    
    # Кликаем ссылку "Зарегистрироваться"
    register_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']")))
    register_link.click()
    
    # Ждем загрузки формы регистрации
    wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Зарегистрироваться']")))
    
    # Заполняем форму регистрации
    name_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Имя']/following-sibling::input")))
    name_input.clear()
    name_input.send_keys(name)
    
    email_input = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input")
    email_input.clear()
    email_input.send_keys(email)
    
    password_input = driver.find_element(By.XPATH, "//input[@type='password']")
    password_input.clear()
    password_input.send_keys(password)
    
    # Кликаем кнопку "Зарегистрироваться"
    register_button = driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']")
    register_button.click()
    
    return email, password

@pytest.fixture
def registered_user(driver, wait):
    """Фикстура для зарегистрированного пользователя"""
    from utils import generate_name, generate_email, generate_password
    
    name = generate_name()
    email = generate_email("99")
    password = generate_password(6)
    
    return register_user(driver, wait, name, email, password)