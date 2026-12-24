# SQL Test Execution Report / Отчёт о тестировании SQL

## 1. Project Information / Информация о проекте

| Field | Value |
|---|---|
| Project | SQL Testing Practice |
| Database | qa_practice |
| DBMS | MariaDB 12.3.2 |
| Database Client | HeidiSQL |
| Tables | users, orders |
| Test Type | Database Testing |

## 2. Test Execution Summary / Итоги выполнения

| Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
| Pass Rate | 100% |

## 3. Testing Scope / Объём тестирования

The following areas were tested:

- Data retrieval and filtering (`SELECT`, `WHERE`).
- Sorting and limiting results (`ORDER BY`, `LIMIT`).
- NULL and empty value checks.
- Aggregation (`COUNT`, `GROUP BY`, `HAVING`).
- Relationships between tables (`INNER JOIN`, `LEFT JOIN`).
- Duplicate email detection.
- Required field validation.
- Order amount validation.
- Order status validation.

Проверены следующие области:

- Получение и фильтрация данных.
- Сортировка и ограничение результатов.
- Проверка NULL и пустых значений.
- Агрегация данных.
- Связи между таблицами.
- Поиск дубликатов email.
- Проверка обязательных полей.
- Проверка сумм и статусов заказов.

## 4. Test Results / Результаты тестирования

All 15 SQL test cases passed successfully.

Key results:

- 5 users found in the users table.
- 5 orders found in the orders table.
- 2 users registered in Moscow.
- 3 users older than 25.
- 4 cities represented in the users table.
- 5 orders successfully joined with user records.
- Alex Smirnov identified as a user without orders.
- No duplicate emails found.
- No missing required user fields found.
- No invalid order amounts found.
- No invalid order statuses found.

Все 15 SQL-тест-кейсов завершились успешно.

## 5. Defects / Обнаруженные дефекты

No defects were detected during the executed SQL checks.

В ходе выполненных SQL-проверок дефекты не обнаружены.

## 6. Conclusion / Заключение

The database passed all 15 executed SQL test cases.

The tested data met the defined validation criteria. No data quality issues were identified within the scope of this testing.

База данных успешно прошла все 15 выполненных SQL-тест-кейсов. В рамках проведённых проверок проблем с качеством данных не обнаружено.

## 7. Test Environment / Тестовое окружение

- OS: Windows
- DBMS: MariaDB 12.3.2
- Database Client: HeidiSQL
- Database: qa_practice
