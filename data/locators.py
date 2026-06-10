from selenium.webdriver.common.by import By


class Locators:

    # Кнопка "Войти в аккаунт"
    LOGIN_TO_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[text()='Войти в аккаунт']"
    )

    # ссылка "Войти"
    LOGIN_LINK = (
        By.XPATH,
        "//a[text()='Войти']"
    )

    # Кнопка "Личный кабинет"
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//p[text()='Личный Кабинет']"
    )

    # Кнопка "Конструктор"
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//p[text()='Конструктор']"
    )

    # Логотип Stellar Burgers
    LOGO_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'AppHeader_header__logo')]"
    )

    # Поле имени при регистрации
    NAME_INPUT = (
        By.XPATH,
        "//label[text()='Имя']/following-sibling::input"
    )

    # Поле email
    EMAIL_INPUT = (
        By.XPATH,
        "//label[text()='Email']/following-sibling::input"
    )

    # Поле пароля
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@name='Пароль']"
    )

    # Кнопка "Зарегистрироваться"
    REGISTER_BUTTON = (
        By.XPATH,
        "//button[text()='Зарегистрироваться']"
    )

    # Ошибка пароля
    INVALID_PASSWORD_TEXT = (
        By.XPATH,
        "//p[text()='Некорректный пароль']"
    )

    # Кнопка "Войти"
    LOGIN_BUTTON = (
        By.XPATH, 
        "//*[text()='Войти']"
    )

    # Ссылка "Зарегистрироваться"
    REGISTER_LINK = (
        By.XPATH,
        "//a[text()='Зарегистрироваться']"
    )

    # Ссылка "Восстановить пароль"
    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        "//a[text()='Восстановить пароль']"
    )

    # Кнопка "Выход"
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[text()='Выход']"
    )

    # Раздел "Булки"
    BUNS_SECTION = (
        By.XPATH,
        "//span[text()='Булки']"
    )
   
    BUNS_ACTIVE_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[text()='Булки']]"
    )

    # Раздел "Соусы"
    SAUCES_SECTION = (
        By.XPATH,
        "//span[text()='Соусы']"
    )

    SAUCES_ACTIVE_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[text()='Соусы']]"
    )

    # Раздел "Начинки"
    FILLINGS_SECTION = (
        By.XPATH,
        "//span[text()='Начинки']"
    )

    FILLINGS_ACTIVE_TAB = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current') and .//span[text()='Начинки']]"
    )