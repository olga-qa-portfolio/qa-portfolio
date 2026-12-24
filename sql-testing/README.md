# SQL Testing / Тестирование баз данных

## About the Project / О проекте

This project demonstrates practical SQL database testing skills using MariaDB and HeidiSQL.

The project includes SQL queries, test cases, and test execution results for validating database data and relationships.

Этот проект демонстрирует практические навыки тестирования баз данных с использованием MariaDB и HeidiSQL.

В проект входят SQL-запросы, тест-кейсы и отчёт о результатах проверки данных и связей между таблицами.

## Tools and Technologies / Инструменты и технологии

- **DBMS:** MariaDB 12.3.2
- **Database Client:** HeidiSQL
- **SQL:** SELECT, WHERE, ORDER BY, LIMIT, COUNT, GROUP BY, HAVING, INNER JOIN, LEFT JOIN
- **Operating System:** Windows

## Database Structure / Структура базы данных

Database name: `qa_practice`

### Table: users

| Column | Description |
|---|---|
| id | Unique user identifier |
| name | User name |
| email | User email |
| age | User age |
| city | User city |

### Table: orders

| Column | Description |
|---|---|
| id | Unique order identifier |
| user_id | User identifier (Foreign Key) |
| product | Product name |
| amount | Order amount |
| status | Order status |

The `orders.user_id` field references `users.id`.

## Testing Scope / Область тестирования

The following SQL testing activities were performed:

1. Data retrieval and filtering.
2. Sorting and limiting query results.
3. NULL and empty value validation.
4. Record counting and aggregation.
5. Data grouping and filtering grouped results.
6. INNER JOIN and LEFT JOIN validation.
7. Duplicate email detection.
8. Required field validation.
9. Order amount validation.
10. Order status validation.

Выполнены следующие проверки:

1. Получение и фильтрация данных.
2. Сортировка и ограничение результатов.
3. Проверка NULL и пустых значений.
4. Подсчёт и группировка записей.
5. Проверка связей между таблицами.
6. Поиск дубликатов email.
7. Проверка обязательных полей.
8. Проверка сумм и статусов заказов.

## Test Results / Результаты тестирования

| Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Blocked | 0 |
| Pass Rate | 100% |

All 15 executed test cases passed successfully.

Все 15 выполненных тест-кейсов завершились успешно.

## Project Files / Файлы проекта

- [SQL Test Cases](test-cases/sql-test-cases.md)
- [SQL Test Execution Report](test-reports/sql-test-execution-report.md)
- [Screenshots](screenshots/)

## Conclusion / Заключение

This project demonstrates practical experience in SQL queries, data validation, aggregation, and relational database testing.

Проект демонстрирует практические навыки работы с SQL, проверки качества данных, агрегации и тестирования связей между таблицами.
