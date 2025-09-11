from selenium.webdriver.common.by import By


class MainPage:
    """
    Этот класс представляет сущность "Страница товаров".
    """
    def __init__(self, browser: str) -> None:
        """Конструктор инициализирует браузер.
        В пременую browser передаем веб-драйвер.
        """
        self.driver = browser

    def add_product(self) -> None:
        """Нажимает кнопки для выбора товара"""
        self.driver.find_element(
            By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack").click()
        self.driver.find_element(
            By.CSS_SELECTOR, "#add-to-cart-sauce-labs-bolt-t-shirt").click()
        self.driver.find_element(
            By.CSS_SELECTOR, "#add-to-cart-sauce-labs-onesie").click()

    def icon_cart(self) -> None:
        """
        Находит кнопку корзины и нажимает.
        """
        self.driver.find_element(
            By.CSS_SELECTOR, "#shopping_cart_container").click()
