from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from FormPage import FormPage


edge_driver_path = r"C:\Users\Киси\OneDrive\Desktop\msedgedriver.exe"


def test_fill_form():
    browser = webdriver.Edge(service=EdgeService(edge_driver_path))
    form_page = FormPage(browser)
    form_page.open()
    form_page.fill_in_the_fields()
    form_page.submit()

    form_page.check_zip_code_error()
    form_page.check_fileds_success()

    browser.quit()
