from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AutorizPage:
    """
    Этот класс представляет сущность "Авторизация пользователя".
    """
    def __init__(self, browser: str) -> None:
        """
        Конструктор инициализирует браузер, использует неявное ожидание
        и увеличивает окно браузера.
        Для переменной browser передаем веб-драйвер.
        """
        self.driver = browser
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

    def open(self) -> None:
        """Открывает страницу магазина"""
        self.driver.get("https://www.saucedemo.com/")

    def authorization_fields(self, username: str, password: str) -> None:
        """
        Находит поля авторизации и заполняит их данными пользователя
        """
        self.driver.find_element(
            By.CSS_SELECTOR, "#user-name").send_keys(username)
        self.driver.find_element(
            By.CSS_SELECTOR, "#password").send_keys(password)

    def button_login(self) -> None:
        """
        Находит кнопку login, нажимает и ждет,
        пока она пропадет на странице.
        """
        self.driver.find_element(By.CSS_SELECTOR, "#login-button").click()
        WebDriverWait(self.driver, 5).until_not(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, "#login-button")))
