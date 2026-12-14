"""Базовый класс Page Object: общие действия для любой страницы."""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=5):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)
        return self

    @property
    def title(self):
        return self.driver.title

    def find(self, locator):
        """Дождаться появления элемента в DOM и вернуть его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        """Очистить поле и ввести текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def select_by_text(self, locator, text):
        Select(self.find(locator)).select_by_visible_text(text)

    def set_checkbox(self, locator, checked):
        element = self.find(locator)
        if element.is_selected() != checked:
            element.click()

    def text_of(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        return self.find(locator).is_displayed()

    def screenshot(self, path):
        """Снимок всей страницы: окно временно растягивается по высоте."""
        size = self.driver.get_window_size()
        height = self.driver.execute_script(
            'return document.documentElement.scrollHeight')
        self.driver.set_window_size(size['width'], height + 150)
        self.driver.execute_script('window.scrollTo(0, 0)')
        self.driver.save_screenshot(str(path))
        self.driver.set_window_size(size['width'], size['height'])
