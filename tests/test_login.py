import pytest
from locators import *

class TestLogin:
    def test_login_from_main_page(self, driver, helpers, registered_user):
        """Тест входа через кнопку на главной странице"""
        helpers.login_user(registered_user["email"], registered_user["password"])
      
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_personal_account(self, driver, helpers, registered_user):
        """Тест входа через кнопку 'Личный кабинет'"""              
        # Открываем главную страницу
        helpers.open_main_page()
        
        # Кликаем кнопку "Личный кабинет"
        personal_account_button = helpers.wait_for_clickable(PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(EMAIL_INPUT_LOGIN)
        email_input.send_keys(registered_user["email"])
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(registered_user["password"])
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_registration_page(self, driver, helpers, registered_user):
        """Тест входа через кнопку в форме регистрации"""
        # Открываем главную страницу
        helpers.open_main_page()
        
        # Переходим к регистрации
        login_button = helpers.wait_for_clickable(LOGIN_BUTTON_MAIN)
        login_button.click()
        
        register_link = helpers.wait_for_clickable(REGISTER_LINK)
        register_link.click()
        
        # Кликаем ссылку "Войти" на странице регистрации
        login_link = helpers.wait_for_clickable(LOGIN_LINK)
        login_link.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(EMAIL_INPUT_LOGIN)
        email_input.send_keys(registered_user["email"])
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(registered_user["password"])
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"

    def test_login_from_password_recovery(self, driver, helpers, registered_user):
        """Тест входа через кнопку в форме восстановления пароля"""
        # Открываем главную страницу
        helpers.open_main_page()
        
        # Переходим к восстановлению пароля
        login_button = helpers.wait_for_clickable(LOGIN_BUTTON_MAIN)
        login_button.click()
        
        recover_link = helpers.wait_for_clickable(RECOVER_PASSWORD_LINK)
        recover_link.click()
        
        # Кликаем ссылку "Войти" на странице восстановления пароля
        login_link = helpers.wait_for_clickable(LOGIN_LINK)
        login_link.click()
        
        # Заполняем форму входа
        email_input = helpers.wait_for_element(EMAIL_INPUT_LOGIN)
        email_input.send_keys(registered_user["email"])
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(registered_user["password"])
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем, что вход выполнен
        order_button = helpers.wait_for_element(ORDER_BUTTON)
        assert order_button.is_displayed(), "Вход не выполнен"
        