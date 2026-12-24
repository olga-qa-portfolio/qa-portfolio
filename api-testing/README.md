# API Testing — JSONPlaceholder

## Overview / Обзор

This section contains practical API testing examples using Postman and the JSONPlaceholder test API.

В этом разделе представлены практические примеры тестирования API с использованием Postman и тестового сервиса JSONPlaceholder.

## Application Under Test / Объект тестирования

- **API:** JSONPlaceholder
- **Base URL:** https://jsonplaceholder.typicode.com
- **Resource:** `/posts`
- **Tool:** Postman
- **Testing type:** Manual API Testing and Automated Response Validation

## HTTP Methods Tested / Проверенные HTTP-методы

| Method | Description | Result |
|---|---|---|
| GET | Retrieve a post | 5 Passed |
| POST | Create a post | 5 Passed |
| PUT | Update a post | 5 Passed |
| PATCH | Partially update a post | 5 Passed |
| DELETE | Delete a post | 3 Passed |

## Test Results / Результаты тестирования

- Total automated checks: **23**
- Passed: **23**
- Failed: **0**

All automated checks passed successfully.

Все автоматические проверки завершились успешно.

## Tools / Инструменты

- Postman
- JavaScript (Post-response scripts)
- JSON
- GitHub

## Collection / Коллекция

[JSONPlaceholder API Testing Collection](postman/JSONPlaceholder-API-Testing.postman_collection.json)

The Postman collection contains five HTTP requests with automated response validation.

Коллекция содержит пять HTTP-запросов с автоматической проверкой ответов.

## Important Note / Важное примечание

JSONPlaceholder is a fake online REST API for testing and prototyping. It simulates data creation, updates and deletion, but does not permanently save changes to its database.

JSONPlaceholder — это тестовый REST API. Он имитирует создание, изменение и удаление данных, но не сохраняет изменения в постоянной базе данных.
