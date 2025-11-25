import pytest
from locators import *

class TestConstructor:
    def test_buns_section(self, driver, helpers):
        """Тест перехода к разделу 'Булки'"""
        helpers.open_main_page()
        
        # Сначала переходим на другой раздел, потом возвращаемся к Булки
        # Кликаем раздел "Соусы"
        sauces_section = helpers.wait_for_clickable(SAUCES_SECTION)
        helpers.click_with_actions(sauces_section)
        
        # Ждем активации раздела "Соусы"
        helpers.wait_for_section_change("Соусы")
        
        # Теперь кликаем раздел "Булки"
        buns_section = helpers.wait_for_clickable(BUNS_SECTION)
        helpers.click_with_actions(buns_section)
        
        # Ждем активации раздела "Булки"
        helpers.wait_for_section_change("Булки")
        
        # Проверяем, что раздел "Булки" активен
        active_section = helpers.wait_for_element(ACTIVE_SECTION)
        assert "Булки" in active_section.text

    def test_sauces_section(self, driver, helpers):
        """Тест перехода к разделу 'Соусы'"""
        helpers.open_main_page()
        
        # Кликаем раздел "Соусы"
        sauces_section = helpers.wait_for_clickable(SAUCES_SECTION)
        helpers.click_with_actions(sauces_section)
        
        # Ждем активации раздела "Соусы"
        helpers.wait_for_section_change("Соусы")
        
        # Проверяем, что раздел "Соусы" активен
        active_section = helpers.wait_for_element(ACTIVE_SECTION)
        assert "Соусы" in active_section.text

    def test_fillings_section(self, driver, helpers):
        """Тест перехода к разделу 'Начинки'"""
        helpers.open_main_page()
        
        # Кликаем раздел "Начинки"
        fillings_section = helpers.wait_for_clickable(FILLINGS_SECTION)
        helpers.click_with_actions(fillings_section)
        
        # Ждем активации раздела "Начинки"
        helpers.wait_for_section_change("Начинки")
        
        # Проверяем, что раздел "Начинки" активен
        active_section = helpers.wait_for_element(ACTIVE_SECTION)
        assert "Начинки" in active_section.text
        