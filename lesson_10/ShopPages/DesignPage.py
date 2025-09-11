from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DesingPage:
    """
    Этот класс представляет сущность "Оформление заказа".
    Пользовательские данные: имя, фамилия и индекс.
    """
    def __init__(self, browser: str) -> None:
        """Конструктор инициализирует браузер.
        В пременую browser передаем веб-драйвер.
        """
        self.driver = browser

    def user_fields(self, name: str, last_name: str, index: int) -> None:
        """
        Находит поля пользователя и заполняет их данными.
        """
        self.driver.find_element(
            By.CSS_SELECTOR, "#first-name").send_keys(name)
        self.driver.find_element(
            By.CSS_SELECTOR, "#last-name").send_keys(last_name)
        self.driver.find_element(
            By.CSS_SELECTOR, "#postal-code").send_keys(index)

    def button_continue(self) -> None:
        """
        Находит кнопку continue("#continue"), нажимает
        и ждет пока она пропадет на странице.
        """
        self.driver.find_element(By.CSS_SELECTOR, "#continue").click()
        WebDriverWait(self.driver, 5).until_not(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, "#continue")))

    def check_total(self) -> None:
        """
        Проверяет итоговую стоимость на странице.
        """
        res = self.driver.find_element(
            By.CSS_SELECTOR, "div.summary_total_label").text
        assert res == "Total: $58.29"
