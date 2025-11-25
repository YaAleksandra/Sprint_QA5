import pytest
from locators import *
from helpers import Helpers
from utils import generate_name, generate_email, generate_password, generate_short_password

class TestRegistration:
    def test_successful_registration(self, driver, helpers, user_credentials):
        """Тест успешной регистрации"""
        name, email, password = user_credentials
                
        # Открываем главную страницу
        helpers.open_main_page()
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = helpers.wait_for_clickable(LOGIN_BUTTON_MAIN)
        login_button.click()
        
        # Кликаем ссылку "Зарегистрироваться"
        register_link = helpers.wait_for_clickable(REGISTER_LINK)
        register_link.click()
        
        # Заполняем форму регистрации
        name_input = helpers.wait_for_element(NAME_INPUT_REGISTER)
        name_input.send_keys(name)
        
        email_input = driver.find_element(*EMAIL_INPUT_REGISTER)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_REGISTER)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Зарегистрироваться"
        register_button = driver.find_element(*REGISTER_BUTTON)
        register_button.click()
        
        # Проверяем, что произошел переход на страницу входа
        login_title = helpers.wait_for_element(LOGIN_PAGE_TITLE)
        assert login_title.is_displayed(), "Не произошел переход на страницу входа после регистрации"

    def test_registration_with_short_password(self, driver, helpers):
        """Тест регистрации с коротким паролем"""
        # Генерация тестовых данных с коротким паролем
        name = generate_name()
        email = generate_email("99")
        short_password = generate_short_password()
        
        # Открываем главную страницу
        helpers.open_main_page()
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = helpers.wait_for_clickable(LOGIN_BUTTON_MAIN)
        login_button.click()
        
        # Кликаем ссылку "Зарегистрироваться"
        register_link = helpers.wait_for_clickable(REGISTER_LINK)
        register_link.click()
        
        # Заполняем форму регистрации
        name_input = helpers.wait_for_element(NAME_INPUT_REGISTER)
        name_input.send_keys(name)
        
        email_input = driver.find_element(*EMAIL_INPUT_REGISTER)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_REGISTER)
        password_input.send_keys(short_password)
        
        # Кликаем кнопку "Зарегистрироваться"
        register_button = driver.find_element(*REGISTER_BUTTON)
        register_button.click()
        
        # Проверяем сообщение об ошибке
        error_message = helpers.wait_for_element(PASSWORD_ERROR)
        assert error_message.is_displayed(), "Сообщение об ошибке не отображается"
        assert "Некорректный пароль" in error_message.text, f"Неверное сообщение об ошибке: {error_message.text}"