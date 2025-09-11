from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """
    Этот класс представляет сущность "Корзина".
    """
    def __init__(self, browser: str) -> None:
        """Конструктор инициализирует браузер.
        В пременую browser передаем веб-драйвер.
        """
        self.driver = browser

    def button_checkout(self) -> None:
        """
        Находит кнопку checkout, нажимает
        и ждет пока она пропадет на странице.
        """
        self.driver.find_element(By.CSS_SELECTOR, "#checkout").click()
        WebDriverWait(self.driver, 5).until_not(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, "#checkout")))
