import pytest
from locators import *
from helpers import Helpers

class TestLogin:
    def test_login_from_main_page(self, driver, test_user_credentials, registered_user):
        """Тест входа через кнопку на главной странице"""
        name, email, password = test_user_credentials
        helpers = Helpers()  # Создаем экземпляр класса
        
        helpers.login_user(driver, email, password)
      
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(driver, ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_personal_account(self, driver, helpers, test_user_credentials):
        """Тест входа через кнопку 'Личный кабинет'"""
        name, email, password = test_user_credentials
        helpers = Helpers()
        
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Кликаем кнопку "Личный кабинет"
        personal_account_button = helpers.wait_for_clickable(driver, PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(driver, EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(driver, ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_registration_page(self, driver, test_user_credentials):
        """Тест входа через кнопку в форме регистрации"""
        name, email, password = test_user_credentials
        helpers = Helpers()
        
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Переходим к регистрации
        login_button = helpers.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
        login_button.click()
        
        register_link = helpers.wait_for_clickable(driver, REGISTER_LINK)
        register_link.click()
        
        # Кликаем ссылку "Войти" на странице регистрации
        login_link = helpers.wait_for_clickable(driver, LOGIN_LINK)
        login_link.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(driver, EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(driver, ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_password_recovery(self, driver, test_user_credentials):
        """Тест входа через кнопку в форме восстановления пароля"""
        name, email, password = test_user_credentials
        helpers = Helpers()
        
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Переходим к восстановлению пароля
        login_button = helpers.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
        login_button.click()
        
        recover_link = helpers.wait_for_clickable(driver, RECOVER_PASSWORD_LINK)
        recover_link.click()
        
        # Кликаем ссылку "Войти" на странице восстановления пароля
        login_link = helpers.wait_for_clickable(driver, LOGIN_LINK)
        login_link.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(driver, EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(driver, ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"