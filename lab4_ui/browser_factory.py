"""Создание отдельного браузера для учебных тестов."""
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def create_driver():
    options = webdriver.ChromeOptions()
    if os.getenv('HEADLESS', '1') == '1':
        options.add_argument('--headless=new')
    options.add_argument('--window-size=1280,900')
    if os.getenv('CI'):
        # в контейнере CI-сервера: без песочницы Chrome и без маленького /dev/shm
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
    binary = os.getenv('CHROME_BINARY')
    if binary:
        options.binary_location = binary
    driver_path = os.getenv('CHROMEDRIVER')
    if not driver_path:
        driver_path = ChromeDriverManager().install()
    return webdriver.Chrome(service=Service(driver_path), options=options)
