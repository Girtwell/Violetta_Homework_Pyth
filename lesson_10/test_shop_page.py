import allure
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from ShopPages.AutorizPage import AutorizPage
from ShopPages.MainPage import MainPage
from ShopPages.CartPage import CartPage
from ShopPages.DesignPage import DesingPage


@allure.title("Интернет-магазин одежды")
@allure.description("")
@allure.feature("Работоспособность магазина")
@allure.severity("Bloker")
@allure.suite("Тест на работу магазина")
def test_shop():
    browser = webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()))
    autoriz_page = AutorizPage(browser)
    with allure.step("Открыть сайт магазина одежды"):
        autoriz_page.open()
    with allure.step("Заполнить поля авторизации"):
        autoriz_page.authorization_fields("standard_user", "secret_sauce")
    with allure.step("Нажать на кнопку login"):
        autoriz_page.button_login()

    main_page = MainPage(browser)
    with allure.step("Выбрать и добавить товары в корзину"):
        main_page.add_product()
    with allure.step("Нажать на иконку корзины"):
        main_page.icon_cart()

    cart_page = CartPage(browser)
    with allure.step("Нажать на кнопку checkout"):
        cart_page.button_checkout()

    desing_page = DesingPage(browser)
    with allure.step("Заполнить поля пользователя"):
        desing_page.user_fields("Виолетта", "Иващенко", "169346")
    with allure.step("Нажать кнопку continue"):
        desing_page.button_continue()
    with allure.step("Проверить итоговую стоимость"):
        desing_page.check_total

    with allure.step("Закрыть браузер"):
        browser.quit()
