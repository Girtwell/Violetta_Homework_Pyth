from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:
    """
    Этот класс представляет сущность "Калькулятор".
    """
    def __init__(self, browser: str) -> None:
        """
        Конструктор инициализирует браузер, использует неявное ожидание
        и увеличивает окно браузера.
        В пременую browser передаем веб-драйвер.
        """
        self.driver = browser
        self.driver.implicitly_wait(4)
        self.driver.maximize_window()

    def open(self) -> None:
        """Открывает страницу калькулятора"""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
            )

    def input_field(self, seconds: int) -> None:
        """
        Находит поле "Время ожидания",
        очищает и заполняет значение.
        """
        self.driver.find_element(By.CSS_SELECTOR, "#delay").clear()
        self.driver.find_element(By.CSS_SELECTOR, "#delay").send_keys(seconds)

    def calculator_buttons(self) -> None:
        """
        Находит кнопки калькулятора и нажимает на них.
        """
        self.driver.find_element(
            By.XPATH, '//*[@id="calculator"]/div[2]/span[1]').click()
        self.driver.find_element(
            By.XPATH, '//*[@id="calculator"]/div[2]/span[4]').click()
        self.driver.find_element(
            By.XPATH, '//*[@id="calculator"]/div[2]/span[2]').click()
        self.driver.find_element(
            By.XPATH, '//*[@id="calculator"]/div[2]/span[15]').click()

    def output_field_result(self) -> None:
        """
        Ждёт когда у веб-элемента "Поле вывода для введеных значений
        и результата калькулятора(".screen") повится результат "15"
        """
        WebDriverWait(self.driver, 60).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".screen")))
        WebDriverWait(self.driver, 60).until(
            EC.text_to_be_present_in_element((
                By.CSS_SELECTOR, ".screen"), "15"))

    def check_result(self) -> None:
        """
        Проверяет, что в "Поле вывода для введеных значений
        и результата калькулятора(".screen") результат равен "15"
        """
        res = self.driver.find_element(By.CSS_SELECTOR, ".screen").text
        assert res == "15"
