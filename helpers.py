from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from locators import *
from constants import BASE_URL

class Helpers:
    @staticmethod
    def wait_for_element(driver, locator, timeout=10):
        """Ожидание элемента"""
        return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
    
    @staticmethod
    def wait_for_clickable(driver, locator, timeout=10):
        """Ожидание кликабельного элемента"""
        return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    
    @staticmethod
    def wait_for_page_load(driver, timeout=10):
        """Ожидание загрузки страницы"""
        WebDriverWait(driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    @staticmethod
    def open_main_page(driver):
        """Открытие главной страницы"""
        driver.get(BASE_URL)
        Helpers.wait_for_element(driver, MAIN_PAGE_TITLE)
    
    @staticmethod
    def login_user(driver, email, password):
        """Вход пользователя"""
        Helpers.open_main_page(driver)

        try:
            driver.find_element(*ORDER_BUTTON)
            return
        except:
            pass
        
        # Кликаем кнопку "Войти в аккаунт"
        login_button = Helpers.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
        login_button.click()
        
        # Заполняем форму входа
        email_input = Helpers.wait_for_element(driver, EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        # Кликаем кнопку "Войти"
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        # Проверяем что вход выполнен
        Helpers.wait_for_element(driver, ORDER_BUTTON)
    
    @staticmethod
    def click_with_actions(driver, element):
        """Клик с использованием ActionChains"""
        actions = ActionChains(driver)
        actions.move_to_element(element).click().perform()
    
    @staticmethod
    def wait_for_section_change(driver, expected_text, timeout=5):
        """Ожидание изменения активного раздела"""
        WebDriverWait(driver, timeout).until(
            lambda driver: expected_text in driver.find_element(*ACTIVE_SECTION).text
        )

        def open_main_page(self, driver):
        """Открытие главной страницы (экземплярный метод)"""
        driver.get(BASE_URL)
        self.wait_for_element(driver, MAIN_PAGE_TITLE)
    
    def login_user(self, driver, email, password):
        """Вход пользователя (экземплярный метод)"""
        self.open_main_page(driver)
        
        try:
            driver.find_element(*ORDER_BUTTON)
            return
        except:
            pass
        
        login_button = self.wait_for_clickable(driver, LOGIN_BUTTON_MAIN)
        login_button.click()
        
        email_input = self.wait_for_element(driver, EMAIL_INPUT_LOGIN)
        email_input.send_keys(email)
        
        password_input = driver.find_element(*PASSWORD_INPUT_LOGIN)
        password_input.send_keys(password)
        
        login_button = driver.find_element(*LOGIN_BUTTON)
        login_button.click()
        
        self.wait_for_element(driver, ORDER_BUTTON)