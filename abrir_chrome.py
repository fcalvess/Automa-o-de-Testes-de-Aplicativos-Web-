from selenium import webdriver
from data import URBAN_ROUTES_URL

def abrir_chrome():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URBAN_ROUTES_URL)
    return driver
