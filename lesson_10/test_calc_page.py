import allure
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from CalcPage import CalcPage


@allure.title("Проверка работоспособности калькулятора")
@allure.description("на сайте есть поле ожидание времени")
@allure.feature("Работоспособность калькулятора")
@allure.severity("Bloker")
@allure.suite("Тест на работу Калькулятора")
def test_calc():
    browser = webdriver.Chrome(service=ChromeService(
        ChromeDriverManager().install()))
    calc_page = CalcPage(browser)
    with allure.step("Зайти на страницу калькулятора"):
        calc_page.open()
    with allure.step("В поле ожидание времени указать 45 секунд"):
        calc_page.input_field("45")
    with allure.step("Нажать на кнопки калькулятора: '7', '+', '8', '='"):
        calc_page.calculator_buttons()
    with allure.step("Подождать, когда в поле вывода отобразиться 15"):
        calc_page.output_field_result()
    with allure.step("Провереть, что ожидаемый результат равен 15"):
        calc_page.check_result()
    with allure.step("Закрыть браузер"):
        browser.quit()
