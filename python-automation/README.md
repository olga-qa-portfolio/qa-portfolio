# Python Test Automation

# Python Test Automation (RU)

## Описание проекта

Учебный проект по автоматизации тестирования на Python с использованием pytest.

В проекте реализованы автоматические проверки функции определения совершеннолетия пользователя.

## Используемые технологии

- Python 3.14
- pytest 9.2.0

## Структура проекта

```text
python-automation/
├── age_checker.py
├── first_test.py
├── requirements.txt
├── README.md
└── tests/
    └── test_age.py
```

## Покрытие тестами

- Проверка возраста от 0 до 25 лет.
- Проверка граничных значений (17 и 18 лет).
- Проверка некорректного типа данных.
- Проверка отрицательного возраста.
- Проверка логических значений (`True` и `False`).

## Запуск тестов

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

Запуск тестов:

```bash
python -m pytest -v
```

## Результаты

- Total: 8
- Passed: 8
- Failed: 0

---

# Python Test Automation (EN)

## Project Description

A learning project focused on test automation using Python and pytest.

The project contains automated tests for a function that checks whether a user is an adult.

## Technologies

- Python 3.14
- pytest 9.2.0

## Test Coverage

- Age validation.
- Boundary value testing (17 and 18).
- Invalid data type handling.
- Negative age validation.
- Boolean value validation.

## Test Execution

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest -v
```

## Test Results

- Total: 8
- Passed: 8
- Failed: 0