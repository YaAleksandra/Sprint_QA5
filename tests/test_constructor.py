import pytest
from locators import *
from helpers import Helpers
from constants import BASE_URL

class TestConstructor:
    def test_buns_section(self, driver, helpers):
        """Тест перехода к разделу 'Булки'"""
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Сначала переходим на другой раздел, потом возвращаемся к Булки
        # Кликаем раздел "Соусы"
        sauces_section = helpers.wait_for_clickable(driver, SAUCES_SECTION)
        helpers.click_with_actions(driver, sauces_section)
        
        # Ждем активации раздела "Соусы"
        helpers.wait_for_section_change(driver, "Соусы")
        
        # Теперь кликаем раздел "Булки"
        buns_section = helpers.wait_for_clickable(driver, BUNS_SECTION)
        helpers.click_with_actions(driver, buns_section)
        
        # Ждем активации раздела "Булки"
        helpers.wait_for_section_change(driver, "Булки")
        
        # Проверяем, что раздел "Булки" активен
        active_section = helpers.wait_for_element(driver, ACTIVE_SECTION)
        assert "Булки" in active_section.text, f"Раздел 'Булки' не активен. Активный раздел: {active_section.text}"

    def test_sauces_section(self, driver, helpers):
        """Тест перехода к разделу 'Соусы'"""
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Кликаем раздел "Соусы"
        sauces_section = helpers.wait_for_clickable(driver, SAUCES_SECTION)
        helpers.click_with_actions(driver, sauces_section)
        
        # Ждем активации раздела "Соусы"
        helpers.wait_for_section_change(driver, "Соусы")
        
        # Проверяем, что раздел "Соусы" активен
        active_section = helpers.wait_for_element(driver, ACTIVE_SECTION)
        assert "Соусы" in active_section.text, f"Раздел 'Соусы' не активен. Активный раздел: {active_section.text}"

    def test_fillings_section(self, driver, helpers):
        """Тест перехода к разделу 'Начинки'"""
        # Открываем главную страницу
        helpers.open_main_page(driver)
        
        # Кликаем раздел "Начинки"
        fillings_section = helpers.wait_for_clickable(driver, FILLINGS_SECTION)
        helpers.click_with_actions(driver, fillings_section)
        
        # Ждем активации раздела "Начинки"
        helpers.wait_for_section_change(driver, "Начинки")
        
        # Проверяем, что раздел "Начинки" активен
        active_section = helpers.wait_for_element(driver, ACTIVE_SECTION)
        assert "Начинки" in active_section.text, f"Раздел 'Начинки' не активен. Активный раздел: {active_section.text}"