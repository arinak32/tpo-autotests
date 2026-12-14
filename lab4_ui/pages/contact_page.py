"""Page Object для формы обратной связи contact.html."""
from pathlib import Path
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

PAGE_FILE = Path(__file__).resolve().parent.parent / 'contact.html'


class ContactPage(BasePage):
    URL = PAGE_FILE.as_uri()

    FORM = (By.ID, 'contact-form')
    NAME = (By.ID, 'name')
    EMAIL = (By.ID, 'email')
    PHONE = (By.ID, 'phone')
    TOPIC = (By.ID, 'topic')
    MESSAGE = (By.ID, 'message')
    CONSENT = (By.ID, 'consent')
    SUBMIT = (By.ID, 'submit')
    SUCCESS = (By.ID, 'success')
    SUCCESS_TEXT = (By.ID, 'success-text')
    AGAIN = (By.ID, 'again')
    FIELDS = ('name', 'email', 'phone', 'topic', 'message', 'consent')

    def open(self):
        return super().open(self.URL)

    def fill_form(self, name=None, email=None, phone=None, topic=None,
                  message=None, consent=None):
        """Заполнить переданные поля; None означает «поле не трогать»."""
        if name is not None:
            self.type(self.NAME, name)
        if email is not None:
            self.type(self.EMAIL, email)
        if phone is not None:
            self.type(self.PHONE, phone)
        if topic is not None:
            self.select_by_text(self.TOPIC, topic)
        if message is not None:
            self.type(self.MESSAGE, message)
        if consent is not None:
            self.set_checkbox(self.CONSENT, consent)
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    def success_message(self):
        return self.find_visible(self.SUCCESS_TEXT).text

    def is_success_shown(self):
        return self.is_visible(self.SUCCESS)

    def is_form_shown(self):
        return self.is_visible(self.FORM)

    def error_for(self, field):
        return self.text_of((By.ID, field + '-error'))

    def errors(self):
        """Все непустые сообщения об ошибках: {поле: текст}."""
        found = {}
        for field in self.FIELDS:
            text = self.error_for(field)
            if text:
                found[field] = text
        return found

    def is_marked_invalid(self, field):
        classes = self.find((By.ID, field)).get_attribute('class') or ''
        return 'invalid' in classes.split()

    def send_again(self):
        self.click(self.AGAIN)
        return self
