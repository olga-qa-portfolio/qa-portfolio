# API Test Cases — JSONPlaceholder

## Test Environment / Тестовая среда

- API: JSONPlaceholder
- Base URL: `https://jsonplaceholder.typicode.com`
- Resource: `/posts`
- Tool: Postman

## GET — Retrieve Post

| ID | Test Case | Expected Result |
|---|---|---|
| API-GET-001 | Send GET request to `/posts/1` | Status 200 OK |
| API-GET-002 | Check response time | Less than 2000 ms |
| API-GET-003 | Check `userId` property | Property exists |
| API-GET-004 | Check post ID | ID equals 1 |
| API-GET-005 | Check title | Title is not empty |

## POST — Create Post

| ID | Test Case | Expected Result |
|---|---|---|
| API-POST-001 | Send POST request with valid JSON | Status 201 Created |
| API-POST-002 | Check response ID | ID exists |
| API-POST-003 | Check title | Matches request |
| API-POST-004 | Check body | Matches request |
| API-POST-005 | Check userId | Equals 1 |

## PUT — Update Post

| ID | Test Case | Expected Result |
|---|---|---|
| API-PUT-001 | Send PUT request to `/posts/1` | Status 200 OK |
| API-PUT-002 | Check post ID | ID equals 1 |
| API-PUT-003 | Check title | Updated title is returned |
| API-PUT-004 | Check body | Updated body is returned |
| API-PUT-005 | Check userId | Equals 1 |

## PATCH — Partial Update

| ID | Test Case | Expected Result |
|---|---|---|
| API-PATCH-001 | Send PATCH request with title only | Status 200 OK |
| API-PATCH-002 | Check post ID | ID equals 1 |
| API-PATCH-003 | Check title | Updated title is returned |
| API-PATCH-004 | Check body property | Property exists |
| API-PATCH-005 | Check userId property | Property exists |

## DELETE — Delete Post

| ID | Test Case | Expected Result |
|---|---|---|
| API-DELETE-001 | Send DELETE request to `/posts/1` | Status 200 OK |
| API-DELETE-002 | Check response body | Empty JSON object `{}` |
| API-DELETE-003 | Check response time | Less than 2000 ms |

## Summary / Итоги

- Total test cases: 23
- Passed: 23
- Failed: 0

All test cases were executed successfully in Postman.

Все тест-кейсы успешно выполнены в Postman.
