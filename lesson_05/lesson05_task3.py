from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.FirefoxOptions()
driver = webdriver.Firefox(options=options)
driver.get("http://the-internet.herokuapp.com/inputs")

num_input = driver.find_element(By.CSS_SELECTOR, "input")
num_input.send_keys("Sky")
sleep(2)
num_input.clear()
num_input.send_keys("Pro")
driver.quit()
