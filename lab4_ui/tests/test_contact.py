"""Позитивные и негативные UI-сценарии формы обратной связи.

Номера правил R1–R14 соответствуют таблице принятия решений (decision_table.csv).
"""
from pathlib import Path
import pytest

RESULTS = Path(__file__).resolve().parent.parent / 'results'

VALID = dict(name='Анна', email='anna@example.com', phone='+79991234567',
             topic='Вопрос', message='Хочу узнать расписание занятий.',
             consent=True)


def data(**changes):
    """Валидные данные с заменой отдельных полей."""
    result = dict(VALID)
    result.update(changes)
    return result


# ---------- Позитивные сценарии ----------

def test_positive_all_fields(contact_page):
    """R1: все поля заполнены валидными данными — сообщение об успехе."""
    contact_page.fill_form(**VALID).submit()
    assert contact_page.success_message() == (
        'Спасибо, Анна! Ваше сообщение отправлено.')
    assert not contact_page.is_form_shown()
    RESULTS.mkdir(exist_ok=True)
    contact_page.screenshot(RESULTS / 'positive_success.png')


@pytest.mark.parametrize('rule, changes', [
    ('R2', dict(phone='')),                               # телефон необязателен
    ('R3', dict(name='Ян', message='Ровно 10 с')),        # нижние границы длины
    ('R4', dict(phone='+7 (999) 123-45-67', topic='Жалоба')),
], ids=['R2-no-phone', 'R3-min-lengths', 'R4-phone-with-spaces'])
def test_positive_variants(contact_page, rule, changes):
    form = data(**changes)
    contact_page.fill_form(**form).submit()
    assert contact_page.success_message() == (
        f'Спасибо, {form["name"]}! Ваше сообщение отправлено.')


def test_send_again_resets_form(contact_page):
    """После «Отправить ещё» форма снова видна и пуста."""
    contact_page.fill_form(**VALID).submit()
    contact_page.success_message()
    contact_page.send_again()
    assert contact_page.is_form_shown()
    assert not contact_page.is_success_shown()
    assert contact_page.find(contact_page.NAME).get_attribute('value') == ''


# ---------- Негативные сценарии: пустое обязательное поле ----------

@pytest.mark.parametrize('field, changes, expected', [
    ('name', dict(name=''), 'Введите имя'),
    ('email', dict(email=''), 'Введите email'),
    ('topic', dict(topic=None), 'Выберите тему обращения'),
    ('message', dict(message=''), 'Введите сообщение'),
    ('consent', dict(consent=False), 'Необходимо согласие на обработку данных'),
], ids=['R5-name', 'R7-email', 'R10-topic', 'R11-message', 'R13-consent'])
def test_negative_empty_required_field(contact_page, field, changes, expected):
    contact_page.fill_form(**data(**changes)).submit()
    assert contact_page.error_for(field) == expected
    assert contact_page.errors() == {field: expected}   # других ошибок нет
    assert contact_page.is_marked_invalid(field)
    assert not contact_page.is_success_shown()
    if field == 'email':
        contact_page.screenshot(RESULTS / 'negative_empty_email.png')


# ---------- Негативные сценарии: неверный формат ----------

@pytest.mark.parametrize('field, changes, expected', [
    ('name', dict(name='А'), 'Имя должно содержать от 2 до 50 букв'),
    ('email', dict(email='anna@example'), 'Введите корректный email'),
    ('phone', dict(phone='12345'), 'Телефон в формате +7XXXXXXXXXX'),
    ('message', dict(message='Девять си'),             # 9 символов
     'Сообщение должно содержать от 10 до 500 символов'),
], ids=['R6-name', 'R8-email', 'R9-phone', 'R12-message'])
def test_negative_invalid_format(contact_page, field, changes, expected):
    contact_page.fill_form(**data(**changes)).submit()
    assert contact_page.errors() == {field: expected}
    assert not contact_page.is_success_shown()


def test_negative_all_empty(contact_page):
    """R14: пустая форма — ошибки у всех обязательных полей, у телефона нет."""
    contact_page.submit()
    assert contact_page.errors() == {
        'name': 'Введите имя',
        'email': 'Введите email',
        'topic': 'Выберите тему обращения',
        'message': 'Введите сообщение',
        'consent': 'Необходимо согласие на обработку данных',
    }
    assert contact_page.is_form_shown()
    contact_page.screenshot(RESULTS / 'negative_all_empty.png')


def test_error_cleared_after_fix(contact_page):
    """Ошибка исчезает, когда поле исправлено и форма отправлена повторно."""
    contact_page.fill_form(**data(email='')).submit()
    assert contact_page.error_for('email') == 'Введите email'
    contact_page.fill_form(email='anna@example.com').submit()
    assert contact_page.success_message().startswith('Спасибо, Анна!')
