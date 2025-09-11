from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FormPage:
    """
    Этот класс представляет сущность "Форма заполнения данных".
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
        """Открывает страницу формы"""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    def fill_in_the_fields(self, first_name: str, last_name: str, address: str,
                           city: str, country: str, email: str, phone: str,
                           job_position: str, company: str) -> None:
        """
        Находит веб-элементы "Поля для заполненя данных формы"
        и записывает данные в поля.
        """
        self.fields = {
            self.driver.find_element(
                By.NAME, "first-name").send_keys(first_name),
            self.driver.find_element(
                By.NAME, "last-name").send_keys(last_name),
            self.driver.find_element(
                By.NAME, "address").send_keys(address),
            self.driver.find_element(
                By.NAME, "city").send_keys(city),
            self.driver.find_element(
                By.NAME, "country").send_keys(country),
            self.driver.find_element(
                By.NAME, "e-mail").send_keys(email),
            self.driver.find_element(
                By.NAME, "phone").send_keys(phone),
            self.driver.find_element(
                By.NAME, "job-position").send_keys(job_position),
            self.driver.find_element(
                By.NAME, "company").send_keys(company)
        }

    def submit(self) -> None:
        """
        Ждет пока пропадет кнопка на странице
        """
        self.driver.find_element(
            By.CSS_SELECTOR, "button[type=submit]").click()
        WebDriverWait(self.driver, 10).until_not(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, "btn.btn-outline-primar.mt-3")))

    def check_zip_code_error(self) -> None:
        """
        Проверяет, поле zip-code красное.
        """
        zip_code = self.driver.find_element(By.ID, "zip-code").get_attribute(
            "class")
        assert zip_code == "alert py-2 alert-danger"

    def check_fileds_success(self) -> None:
        """
        Проверяет, что другие поля зелёные.
        """
        poles = [
            "#first-name", "#last-name", "#address", "#city",
            "#country", "#e-mail", "#job-position", "#phone", "#company"]
        for pole in poles:
            pole_class = self.driver.find_element(
                By.CSS_SELECTOR, pole).get_attribute("class")
            assert pole_class == "alert py-2 alert-success"
