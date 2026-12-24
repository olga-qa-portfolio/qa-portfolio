# SQL Test Cases / Тест-кейсы SQL

## Project Information / Информация о проекте

| Field | Value |
|---|---|
| Project | SQL Testing Practice |
| Database | MariaDB 12.3.2 |
| Database name | qa_practice |
| Tables | users, orders |
| Tool | HeidiSQL |

## Test Cases / Тест-кейсы

### TC-SQL-001 — Verify total users count / Проверка количества пользователей

**Description:** Verify that the users table contains 5 records.

**Preconditions:** Database `qa_practice` exists.

**Steps:**
1. Execute `SELECT COUNT(*) FROM users;`.

**Expected Result:**  The query returns a total count of 5 users.

**Actual Result:** 5 users found.



**Status:** Passed

---

### TC-SQL-002 — Verify filtering users by city / Фильтрация пользователей по городу

**Steps:**
1. Execute `SELECT * FROM users WHERE city = 'Moscow';`.

**Expected Result:** 2 users are returned.

**Actual Result:** 2 users returned.

**Status:** Passed

---

### TC-SQL-003 — Verify filtering users by age / Фильтрация по возрасту

**Steps:**
1. Execute `SELECT * FROM users WHERE age > 25;`.

**Expected Result:** 3 users are returned.

**Actual Result:** 3 users returned.

**Status:** Passed

---

### TC-SQL-004 — Verify filtering user by email / Поиск пользователя по email

**Steps:**
1. Execute `SELECT * FROM users WHERE email = 'maria@example.com';`.

**Expected Result:** Maria Sidorova is returned.

**Actual Result:** 1 matching record returned.

**Status:** Passed

---

### TC-SQL-005 — Verify selected columns / Проверка выбора столбцов

**Steps:**
1. Execute `SELECT name, email FROM users;`.

**Expected Result:** Only name and email columns are displayed. 5 records are returned.

**Actual Result:** 5 records with the selected columns.

**Status:** Passed

---

### TC-SQL-006 — Verify sorting users by age / Сортировка пользователей по возрасту

**Steps:**
1. Execute `SELECT * FROM users ORDER BY age DESC;`.

**Expected Result:** Users are sorted by age in descending order.

**Actual Result:** Users were sorted by age in descending order.

**Status:** Passed

---

### TC-SQL-007 — Verify limiting query results / Ограничение количества результатов

**Steps:**
1. Execute `SELECT * FROM users ORDER BY age DESC LIMIT 2;`.

**Expected Result:** Only 2 oldest users are returned.

**Actual Result:** Alex Smirnov (35) and Ivan Petrov (30) were returned.

**Status:** Passed

---

### TC-SQL-008 — Verify NULL values / Проверка NULL

**Steps:**
1. Execute `SELECT * FROM users WHERE age IS NULL;`.

**Expected Result:** No records are returned.

**Actual Result:** 0 records returned.

**Status:** Passed

---

### TC-SQL-009 — Verify users count by city / Подсчёт пользователей по городам

**Steps:**
1. Execute a query using
   
  SELECT city, COUNT(*) AS users_count

  FROM users
  
  GROUP BY city
  
  ORDER BY users_count DESC;
  

**Expected Result:** The query returns the number of users in each city.

**Actual Result:** Moscow — 2; Saint Petersburg — 1; Novosibirsk — 1; Kazan — 1.

**Status:** Passed

---

### TC-SQL-010 — Verify filtering grouped results / Фильтрация групп

**Steps:**
1. Execute a query using

SELECT city, COUNT(*) AS users_count

FROM users

GROUP BY city

HAVING COUNT(*) > 1;


**Expected Result:** Only cities with more than one user are returned.

**Actual Result:** Moscow — 2 users.

**Status:** Passed

---

### TC-SQL-011 — Verify INNER JOIN / Проверка INNER JOIN

**Steps:**
1. Execute an INNER JOIN between users and orders using users.id = orders.user_id.

**Expected Result:** 5 orders are returned with the corresponding user names.

**Actual Result:** 5 records returned for 4 users.

**Status:** Passed

---

### TC-SQL-012 — Verify users without orders / Поиск пользователей без заказов

**Steps:**
1. Execute a LEFT JOIN between users and orders.
2. Filter records where orders.id IS NULL.

**Expected Result:** Users without orders are returned.

**Actual Result:** Alex Smirnov returned.

**Status:** Passed

---

### TC-SQL-013 — Verify duplicate emails / Проверка дубликатов email

**Steps:**
1. Group users by email.
2. Filter groups using 

SELECT email, COUNT(*) AS duplicates_count

FROM users

GROUP BY email

HAVING COUNT(*) > 1;


**Expected Result:** No duplicate emails are found.

**Actual Result:** 0 records returned.

**Status:** Passed

---

### TC-SQL-014 — Verify required user fields / Проверка обязательных полей

**Steps:**
1. Execute a query checking name and email for NULL or empty values.

**Expected Result:** No users with missing or empty name/email are found.

**Actual Result:** 0 records returned.

**Status:** Passed

---

### TC-SQL-015 — Verify order amount and status / Проверка суммы и статуса заказа

**Steps:**
1. Execute a query checking `amount <= 0`:

SELECT *

FROM orders

WHERE amount <= 0;

2. Execute a query checking statuses outside Completed, Pending and Cancelled:

SELECT *

FROM orders

WHERE status NOT IN ('Completed', 'Pending', 'Cancelled');


**Expected Result:** No orders with invalid amounts or statuses are found.

**Actual Result:** Both queries returned 0 records.

**Status:** Passed

---

## Test Execution Summary / Итоги тестирования

| Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |

## Environment / Окружение

- Database: MariaDB 12.3.2
- Database client: HeidiSQL
- Database: qa_practice
- Tables: users, orders

## Conclusion / Заключение

All 15 SQL test cases were executed successfully.

All performed checks passed. No duplicate emails, missing required user fields, invalid order amounts, or invalid order statuses were detected.

Все 15 SQL-тест-кейсов успешно выполнены. Нарушений в проверенных данных не обнаружено.
