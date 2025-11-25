1. исправлено использование фикстур - убрано дублирование создания экземпляров Helpers
2. добавлены данные реального зарегистрированного пользователя

# Sprint_5
# Stellar Burgers Autotests

Автотесты для сервиса Stellar Burgers.

## структура

├── tests/ # Директория с тестами
│ ├── test_registration.py
│ ├── test_login.py 
│ ├── test_navigation.py 
│ └── test_constructor.py 
├── locators.py # Локаторы элементов
├── helpers.py # Вспомогательные методы
├── constants.py # Константы проекта
├── utils.py # Генераторы тестовых данных
├── conftest.py # Конфигурация Pytest
├── requirements.txt # Зависимости проекта
└── README.md # Документация