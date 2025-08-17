from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    driver.implicitly_wait(4)

    driver.find_element(
        By.CSS_SELECTOR, "#user-name").send_keys("standard_user")
    driver.find_element(
        By.CSS_SELECTOR, "#password").send_keys("secret_sauce")

    driver.find_element(By.CSS_SELECTOR, "#login-button").click()
    WebDriverWait(driver, 5).until_not(
        EC.presence_of_element_located((
            By.CSS_SELECTOR, "#login-button")))

    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack").click()
    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-bolt-t-shirt").click()
    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-onesie").click()

    driver.find_element(By.CSS_SELECTOR, "#shopping_cart_container").click()

    driver.find_element(By.CSS_SELECTOR, "#checkout").click()
    WebDriverWait(driver, 5).until_not(
        EC.presence_of_element_located((
            By.CSS_SELECTOR, "#checkout")))

    driver.find_element(
        By.CSS_SELECTOR, "#first-name").send_keys("Виолетта")
    driver.find_element(
        By.CSS_SELECTOR, "#last-name").send_keys("Иващенко")
    driver.find_element(
        By.CSS_SELECTOR, "#postal-code").send_keys("169346")

    driver.find_element(By.CSS_SELECTOR, "#continue").click()
    WebDriverWait(driver, 5).until_not(
        EC.presence_of_element_located((
            By.CSS_SELECTOR, "#continue")))

    res = driver.find_element(By.CSS_SELECTOR, "div.summary_total_label").text
    assert res == "Total: $58.29"

    driver.quit()
