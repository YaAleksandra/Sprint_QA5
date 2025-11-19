import pytest
from locators import *
from helpers import Helpers

class TestNavigation:
    def test_navigate_to_personal_account(self, driver, helpers):
        """Тест перехода в личный кабинет"""
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Кликаем кнопку "Личный кабинет"
        personal_account_button = helpers.wait_for_clickable(driver, PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Проверяем, что открылась страница входа
        login_title = helpers.wait_for_element(driver, LOGIN_PAGE_TITLE)
        assert login_title.is_displayed(), "Не открылась страница входа"

    def test_navigate_from_profile_to_constructor_via_button(self, driver, helpers, registered_user):
        """Тест перехода из личного кабинета в конструктор через кнопку"""
        email, password = registered_user
        
        # Выполняем вход
        helpers.login_user(driver, email, password)
        
        # Переходим в личный кабинет
        personal_account_button = helpers.wait_for_clickable(driver, PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Переходим обратно в конструктор через кнопку
        constructor_button = helpers.wait_for_clickable(driver, CONSTRUCTOR_BUTTON)
        constructor_button.click()
        
        # Проверяем, что вернулись на главную
        main_title = helpers.wait_for_element(driver, MAIN_PAGE_TITLE)
        assert main_title.is_displayed(), "Не вернулись на главную страницу"

    def test_navigate_from_profile_to_constructor_via_logo(self, driver, helpers, registered_user):
        """Тест перехода из личного кабинета в конструктор через логотип"""
        email, password = registered_user
        
        # Выполняем вход
        helpers.login_user(driver, email, password)
        
        # Переходим в личный кабинет
        personal_account_button = helpers.wait_for_clickable(driver, PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Переходим обратно в конструктор через логотип
        logo = helpers.wait_for_clickable(driver, LOGO)
        logo.click()
        
        # Проверяем, что вернулись на главную
        main_title = helpers.wait_for_element(driver, MAIN_PAGE_TITLE)
        assert main_title.is_displayed(), "Не вернулись на главную страницу"

    def test_logout(self, driver, helpers, registered_user):
        """Тест выхода из аккаунта"""
        email, password = registered_user
        
        # Выполняем вход
        helpers.login_user(driver, email, password)
        
        # Переходим в личный кабинет
        personal_account_button = helpers.wait_for_clickable(driver, PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Выходим из аккаунта
        logout_button = helpers.wait_for_clickable(driver, LOGOUT_BUTTON)
        logout_button.click()
        
        # Проверяем, что произошел выход
        login_title = helpers.wait_for_element(driver, LOGIN_PAGE_TITLE)
        assert login_title.is_displayed(), "Выход из аккаунта не выполнен"