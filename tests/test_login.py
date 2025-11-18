import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:
    def test_login_from_main_page(self, driver, wait, registered_user):
        """Тест входа через кнопку на главной странице"""
        email, password = registered_user
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        # Заполняем форму входа
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Проверяем, что вход выполнен (появилась кнопка "Оформить заказ")
        order_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_personal_account(self, driver, wait, registered_user):
        """Тест входа через кнопку 'Личный кабинет'"""
        email, password = registered_user
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Кликаем кнопку "Личный кабинет"
        personal_account_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Личный Кабинет']")))
        personal_account_button.click()
        
        # Заполняем форму входа
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_registration_page(self, driver, wait, registered_user):
        """Тест входа через кнопку в форме регистрации"""
        email, password = registered_user
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Переходим к регистрации
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        register_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']")))
        register_link.click()
        
        # Кликаем ссылку "Войти" на странице регистрации
        login_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Войти']")))
        login_link.click()
        
        # Заполняем форму входа
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_password_recovery(self, driver, wait, registered_user):
        """Тест входа через кнопку в форме восстановления пароля"""
        email, password = registered_user
        
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Переходим к восстановлению пароля
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        recover_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Восстановить пароль']")))
        recover_link.click()
        
        # Кликаем ссылку "Войти" на странице восстановления пароля
        login_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Войти']")))
        login_link.click()
        
        # Заполняем форму входа
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
        assert order_button.is_displayed(), "Вход не выполнен"