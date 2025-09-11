import allure
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from FormPage import FormPage


edge_driver_path = r"C:\Users\Киси\OneDrive\Desktop\drivers\msedgedriver.exe"

user_data = {
    "first_name": "Иван",
    "last_name": "Петров",
    "address": "Ленина, 55-3",
    "city": "Москва",
    "country": "Россия",
    "email": "test@skypro.com",
    "phone": "+7985899998787",
    "job_position": "QA",
    "company": "SkyPro"
}


@allure.title("Заполнение формы данными пользователя")
@allure.description("Данные пользователя указаны в словаре - user_data")
@allure.feature("Заполнение формы")
@allure.severity("Bloker")
@allure.suite("Тест на работу магазина")
def test_fill_form():
    browser = webdriver.Edge(service=EdgeService(edge_driver_path))
    form_page = FormPage(browser)
    with allure.step("Зайти на страницу формы"):
        form_page.open()
    with allure.step("Заполнить поля данными пользователя"):
        form_page.fill_in_the_fields(**user_data)
    with allure.step("Нажать на кнопку submit"):
        form_page.submit()
    with allure.step("Проверить поле zip-code красное"):
        form_page.check_zip_code_error()
    with allure.step("Проверить, что остальные поля зелёные"):
        form_page.check_fileds_success()
    with allure.step("Закрыть браузер"):
        browser.quit()
