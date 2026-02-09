from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//input[@placeholder='Username']")))

username_input = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
username_input.send_keys("standard_user")

password_input = driver.find_element(By.XPATH, "//input[contains(@name,'password')]")
password_input.send_keys("secret_sauce")

boton_login = driver.find_element(By.XPATH, "//*[@id='login-button']")
boton_login.click()

WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, "//div[contains(text(), 'T-Shirt')]/../../..//button")))

boton_agregar = driver.find_element(By.XPATH, "//div[contains(text(), 'T-Shirt')]/../../..//button")
boton_agregar.click()

time.sleep(10)