"""Автотесты REST API JSONPlaceholder на requests + pytest.

Повторяют проверки коллекции Postman postman/LR5_JSONPlaceholder.postman_collection.json.
"""
import os
import re
import pytest
import requests

BASE_URL = os.getenv('BASE_URL', 'https://jsonplaceholder.typicode.com')
TIMEOUT = 10          # секунд на ответ сервера
MAX_TIME_MS = 3000    # то же ограничение, что в Postman
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[a-z]+$', re.IGNORECASE)

NEW_USER = {'name': 'Elizaveta Tereshchenko', 'username': 'liza',
            'email': 'liza@example.com', 'job': 'QA'}
UPDATED_USER = {'id': 1, 'name': 'Leanne Graham (updated)', 'username': 'Bret',
                'email': 'leanne.updated@example.com'}


@pytest.fixture(scope='session')
def api():
    """Одна HTTP-сессия на все тесты."""
    with requests.Session() as session:
        session.headers['Accept'] = 'application/json'
        yield session


def check_common(response):
    """Общие проверки из Postman: время ответа и Content-Type."""
    assert response.elapsed.total_seconds() * 1000 < MAX_TIME_MS
    assert 'application/json' in response.headers['Content-Type']


# ---------- GET: получить пользователя ----------

def test_get_user_status_and_headers(api):
    response = api.get(f'{BASE_URL}/users/1', timeout=TIMEOUT)
    assert response.status_code == 200
    check_common(response)


def test_get_user_structure(api):
    user = api.get(f'{BASE_URL}/users/1', timeout=TIMEOUT).json()
    expected_types = {'id': int, 'name': str, 'username': str, 'email': str,
                      'address': dict, 'phone': str, 'website': str, 'company': dict}
    for field, field_type in expected_types.items():
        assert field in user, f'нет поля {field}'
        assert isinstance(user[field], field_type), f'{field}: неверный тип'
    assert {'street', 'city', 'zipcode', 'geo'} <= user['address'].keys()
    assert {'lat', 'lng'} <= user['address']['geo'].keys()
    assert 'name' in user['company']


def test_get_user_values(api):
    user = api.get(f'{BASE_URL}/users/1', timeout=TIMEOUT).json()
    assert user['id'] == 1
    assert user['name'] == 'Leanne Graham'
    assert user['username'] == 'Bret'
    assert EMAIL_RE.match(user['email'])
    assert user['address']['city'] == 'Gwenborough'


def test_get_users_list(api):
    response = api.get(f'{BASE_URL}/users', timeout=TIMEOUT)
    assert response.status_code == 200
    check_common(response)
    users = response.json()
    assert isinstance(users, list) and len(users) == 10
    for user in users:
        assert {'id', 'name', 'email'} <= user.keys()


@pytest.mark.parametrize('user_id', [1, 5, 10])
def test_get_existing_users(api, user_id):
    """Параметризация: несколько существующих пользователей."""
    response = api.get(f'{BASE_URL}/users/{user_id}', timeout=TIMEOUT)
    assert response.status_code == 200
    assert response.json()['id'] == user_id


def test_get_missing_user_404(api):
    response = api.get(f'{BASE_URL}/users/9999', timeout=TIMEOUT)
    assert response.status_code == 404
    assert response.json() == {}


# ---------- POST: создать пользователя ----------

def test_create_user(api):
    response = api.post(f'{BASE_URL}/users', json=NEW_USER, timeout=TIMEOUT)
    assert response.status_code == 201
    check_common(response)
    body = response.json()
    assert isinstance(body['id'], int)
    assert body['id'] == 11
    for key, value in NEW_USER.items():
        assert body[key] == value


# ---------- PUT: обновить пользователя ----------

def test_update_user(api):
    response = api.put(f'{BASE_URL}/users/1', json=UPDATED_USER, timeout=TIMEOUT)
    assert response.status_code == 200
    check_common(response)
    body = response.json()
    assert body['id'] == 1
    assert body['name'] == UPDATED_USER['name']
    assert body['email'] == UPDATED_USER['email']
