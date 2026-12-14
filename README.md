# Автотесты по дисциплине «Тестирование программного обеспечения»

![Run tests](https://github.com/arinak32/tpo-autotests/actions/workflows/run-tests.yml/badge.svg)

Лабораторная работа № 9 «Интеграция автоматизированных тестов в CI/CD (GitHub Actions)».
Терещенко Е. Е., группа 231-334, Московский Политех.

Автотесты из лабораторных работ, которые автоматически запускаются в GitHub Actions
при каждом push в ветку `main` (ЛР 9).

| Папка | Лабораторная | Что тестируется | Тестов |
|---|---|---|---|
| `lab6_unit` | ЛР 6 | класс `Calculator` — модульные тесты, параметризация | 89 |
| `lab5_api` | ЛР 5 | REST API JSONPlaceholder (`requests`) | 10 |
| `lab4_ui` | ЛР 4 | веб-форма обратной связи, Selenium + Page Object | 16 |

Workflow: [`.github/workflows/run-tests.yml`](.github/workflows/run-tests.yml).

## Локальный запуск

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd lab6_unit && python -m pytest -v && cd ..
cd lab5_api && python -m pytest -v && cd ..
cd lab4_ui && python -m pytest -v && cd ..
```
