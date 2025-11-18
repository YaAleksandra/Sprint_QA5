import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation:
    def test_navigate_to_personal_account(self, driver, wait):
        """Тест перехода в личный кабинет"""
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Кликаем кнопку "Личный кабинет"
        personal_account_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Личный Кабинет']")))
        personal_account_button.click()
        
        # Проверяем, что открылась страница входа
        login_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
        assert login_title.is_displayed(), "Не открылась страница входа"

    def test_navigate_from_profile_to_constructor_via_button(self, driver, wait, registered_user):
        """Тест перехода из личного кабинета в конструктор через кнопку"""
        email, password = registered_user
        
        # Выполняем вход
        driver.get("https://stellarburgers.education-services.ru/")
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Переходим в личный кабинет
        personal_account_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Личный Кабинет']")))
        personal_account_button.click()
        
        # Переходим обратно в конструктор через кнопку
        constructor_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Конструктор']")))
        constructor_button.click()
        
        # Проверяем, что вернулись на главную
        main_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        assert main_title.is_displayed(), "Не вернулись на главную страницу"

    def test_navigate_from_profile_to_constructor_via_logo(self, driver, wait, registered_user):
        """Тест перехода из личного кабинета в конструктор через логотип"""
        email, password = registered_user
        
        # Выполняем вход
        driver.get("https://stellarburgers.education-services.ru/")
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Переходим в личный кабинет
        personal_account_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Личный Кабинет']")))
        personal_account_button.click()
        
        # Переходим обратно в конструктор через логотип
        logo = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")))
        logo.click()
        
        # Проверяем, что вернулись на главную
        main_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        assert main_title.is_displayed(), "Не вернулись на главную страницу"

    def test_logout(self, driver, wait, registered_user):
        """Тест выхода из аккаунта"""
        email, password = registered_user
        
        # Выполняем вход
        driver.get("https://stellarburgers.education-services.ru/")
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти в аккаунт']")))
        login_button.click()
        
        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='name']")))
        email_input.send_keys(email)
        
        password_input = driver.find_element(By.XPATH, "//input[@name='Пароль']")
        password_input.send_keys(password)
        
        login_button = driver.find_element(By.XPATH, "//button[text()='Войти']")
        login_button.click()
        
        # Переходим в личный кабинет
        personal_account_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Личный Кабинет']")))
        personal_account_button.click()
        
        # Выходим из аккаунта
        logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Выход']")))
        logout_button.click()
        
        # Проверяем, что произошел выход (открылась страница входа)
        login_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
        assert login_title.is_displayed(), "Выход из аккаунта не выполнен"