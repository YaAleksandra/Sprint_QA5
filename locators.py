# Главная страница
LOGIN_BUTTON_MAIN = "//button[text()='Войти в аккаунт']"
PERSONAL_ACCOUNT_BUTTON = "//p[text()='Личный Кабинет']"
CONSTRUCTOR_BUTTON = "//p[text()='Конструктор']"
LOGO = "//div[@class='AppHeader_header__logo__2D0X2']"
MAIN_PAGE_TITLE = "//h1[text()='Соберите бургер']"
ORDER_BUTTON = "//button[text()='Оформить заказ']"

# Разделы конструктора - ПРОСТЫЕ ЛОКАТОРЫ
BUNS_SECTION = "//span[text()='Булки']/.."
SAUCES_SECTION = "//span[text()='Соусы']/.."
FILLINGS_SECTION = "//span[text()='Начинки']/.."
ACTIVE_SECTION = "//div[contains(@class, 'current')]"

# Страница входа
LOGIN_PAGE_TITLE = "//h2[text()='Вход']"
EMAIL_INPUT_LOGIN = "//input[@name='name']"
PASSWORD_INPUT_LOGIN = "//input[@name='Пароль']"
LOGIN_BUTTON = "//button[text()='Войти']"
REGISTER_LINK = "//a[text()='Зарегистрироваться']"
RECOVER_PASSWORD_LINK = "//a[text()='Восстановить пароль']"

# Страница регистрации
NAME_INPUT_REGISTER = "//label[text()='Имя']/following-sibling::input"
EMAIL_INPUT_REGISTER = "//label[text()='Email']/following-sibling::input"
PASSWORD_INPUT_REGISTER = "//input[@type='password']"
REGISTER_BUTTON = "//button[text()='Зарегистрироваться']"
LOGIN_LINK = "//a[text()='Войти']"
PASSWORD_ERROR = "//p[contains(@class, 'input__error')]"

# Личный кабинет
LOGOUT_BUTTON = "//button[text()='Выход']"
PROFILE_LINK = "//a[contains(@href, '/account/profile')]"