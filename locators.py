from selenium.webdriver.common.by import By

# Главная страница
LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
LOGO = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")
MAIN_PAGE_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

# Разделы конструктора
BUNS_SECTION = (By.XPATH, "//span[text()='Булки']/..")
SAUCES_SECTION = (By.XPATH, "//span[text()='Соусы']/..")
FILLINGS_SECTION = (By.XPATH, "//span[text()='Начинки']/..")
ACTIVE_SECTION = (By.XPATH, "//div[contains(@class, 'current') and not(contains(@class, 'undefined'))]")

# Страница входа
LOGIN_PAGE_TITLE = (By.XPATH, "//h2[text()='Вход']")
EMAIL_INPUT_LOGIN = (By.XPATH, "//input[@name='name']")
PASSWORD_INPUT_LOGIN = (By.XPATH, "//input[@name='Пароль']")
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
RECOVER_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

# Страница регистрации
NAME_INPUT_REGISTER = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
EMAIL_INPUT_REGISTER = (By.XPATH, "//label[text()='Email']/following-sibling::input")
PASSWORD_INPUT_REGISTER = (By.XPATH, "//input[@type='password']")
REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
PASSWORD_ERROR = (By.XPATH, "//p[contains(@class, 'input__error')]")

# Личный кабинет
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
PROFILE_LINK = (By.XPATH, "//a[contains(@href, '/account/profile')]")