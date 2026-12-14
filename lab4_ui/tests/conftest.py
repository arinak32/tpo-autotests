"""Фикстуры pytest: отдельный браузер и открытая форма для каждого теста."""
import pytest
from browser_factory import create_driver
from pages.contact_page import ContactPage


@pytest.fixture
def driver():
    drv = create_driver()
    try:
        yield drv
    finally:
        drv.quit()


@pytest.fixture
def contact_page(driver):
    return ContactPage(driver).open()
