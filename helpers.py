from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from locators import *
from constants import BASE_URL

class Helpers:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=10):
        """Ожидание элемента"""
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    def wait_for_clickable(self, locator, timeout=10):
        """Ожидание кликабельного элемента"""
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
    
    def wait_for_page_load(self, timeout=10):
        """Ожидание загрузки страницы"""
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    def open_main_page(self):
        """Открытие главной страницы"""
        self.driver.get(BASE_URL)
        self.wait_for_element(MAIN_PAGE_TITLE)
    
    def login_user(self, email, password):
        """Вход пользователя"""
        self.open_main_page()

        if self.is_user_logged_in():
            return
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = self.wait_for_clickable(LOGIN_BUTTON_MAIN)
        login_button.click()
        
        # Заполняем форму входа
        email_input = self.wait_for_element(EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = self.driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = self.driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем что вход выполнен
        self.wait_for_element(ORDER_BUTTON)
    
    def is_user_logged_in(self):
        """Проверка, авторизован ли пользователь"""
        try:
            self.driver.find_element(*ORDER_BUTTON)
            return True
        except:
            return False
    
    def logout_user(self):
        """Выход пользователя"""
        if not self.is_user_logged_in():
            return
        
        # Переходим в личный кабинет
        personal_account_button = self.wait_for_clickable(PERSONAL_ACCOUNT_BUTTON)
        personal_account_button.click()
        
        # Выходим из аккаунта
        logout_button = self.wait_for_clickable(LOGOUT_BUTTON)
        logout_button.click()
        
        # Проверяем, что произошел выход
        self.wait_for_element(LOGIN_PAGE_TITLE)
        
    def click_with_actions(self, element):
        """Клик с использованием ActionChains"""
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()
    
    def wait_for_section_change(self, expected_text, timeout=5):
        """Ожидание изменения активного раздела"""
        WebDriverWait(self.driver, timeout).until(
            lambda driver: expected_text in driver.find_element(*ACTIVE_SECTION).text
        )
