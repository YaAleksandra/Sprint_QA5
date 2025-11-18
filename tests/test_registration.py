import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils import generate_name, generate_email, generate_password, generate_short_password

class TestRegistration:
    def test_successful_registration(self, driver, wait):
        """Тест успешной регистрации"""
        # Генерация тестовых данных
        name = generate_name()
        email = generate_email("99")
        password = generate_password(6)
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        # Кликаем ссылку "Зарегистрироваться"
        register_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']")))
        register_link.click()
        
        # Заполняем форму регистрации
        name_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Имя']/following-sibling::input")))
        name_input.send_keys(name)
        
        email_input = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input")
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@type='password']")
        password_input.send_keys(password)
        
        # Кликаем кнопку "Зарегистрироваться"
        register_button = driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']")
        register_button.click()
        
        # Проверяем, что произошел переход на страницу входа
        login_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
        assert login_title.is_displayed(), "Не произошел переход на страницу входа после регистрации"

    def test_registration_with_short_password(self, driver, wait):
        """Тест регистрации с коротким паролем"""
        # Генерация тестовых данных с коротким паролем
        name = generate_name()
        email = generate_email("99")
        short_password = generate_short_password()
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        # Кликаем ссылку "Зарегистрироваться"
        register_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']")))
        register_link.click()
        
        # Заполняем форму регистрации
        name_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[text()='Имя']/following-sibling::input")))
        name_input.send_keys(name)
        
        email_input = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input")
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@type='password']")
        password_input.send_keys(short_password)
        
        # Кликаем кнопку "Зарегистрироваться"
        register_button = driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']")
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = wait.until(EC.visibility_of_element_located((By.XPATH, "//p[contains(@class, 'input__error')]")))
        assert error_message.is_displayed(), "Сообщение об ошибке не отображается"
        assert "Некорректный пароль" in error_message.text, f"Неверное сообщение об ошибке: {error_message.text}"