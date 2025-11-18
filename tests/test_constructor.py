import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

class TestConstructor:
    def test_buns_section(self, driver, wait):
        """Тест перехода к разделу 'Булки'"""
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Ждем полной загрузки страницы
        wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        time.sleep(2)
        
        # Сначала переходим на другой раздел, потом возвращаемся к Булки
        # Кликаем раздел "Соусы"
        sauces_section = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Соусы']/..")))
        sauces_section.click()
        time.sleep(1)
        
        # Теперь кликаем раздел "Булки"
        buns_section = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Булки']/..")))
        buns_section.click()
        time.sleep(1)
        
        # Проверяем, что раздел "Булки" активен
        active_section = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'current')]")))
        assert "Булки" in active_section.text, f"Раздел 'Булки' не активен. Активный раздел: {active_section.text}"

    def test_sauces_section(self, driver, wait):
        """Тест перехода к разделу 'Соусы'"""
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Ждем полной загрузки страницы
        wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        time.sleep(2)
        
        # Кликаем раздел "Соусы"
        sauces_section = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Соусы']/..")))
        
        # Используем ActionChains для более надежного клика
        actions = ActionChains(driver)
        actions.move_to_element(sauces_section).click().perform()
        
        time.sleep(1)
        
        # Проверяем, что раздел "Соусы" активен
        active_section = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'current')]")))
        assert "Соусы" in active_section.text, f"Раздел 'Соусы' не активен. Активный раздел: {active_section.text}"

    def test_fillings_section(self, driver, wait):
        """Тест перехода к разделу 'Начинки'"""
        # Открываем главную страницу
        driver.get("https://stellarburgers.education-services.ru/")
        
        # Ждем полной загрузки страницы
        wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        time.sleep(2)
        
        # Кликаем раздел "Начинки"
        fillings_section = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Начинки']/..")))
        
        # Используем ActionChains для более надежного клика
        actions = ActionChains(driver)
        actions.move_to_element(fillings_section).click().perform()
        
        time.sleep(1)
        
        # Проверяем, что раздел "Начинки" активен
        active_section = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'current')]")))
        assert "Начинки" in active_section.text, f"Раздел 'Начинки' не активен. Активный раздел: {active_section.text}"