# Checkout — Test Cases

## Project Information

- **Project:** SauceDemo
- **Module:** Checkout
- **URL:** https://www.saucedemo.com/
- **Test Type:** Functional Testing, Negative Testing
- **Environment:** Google Chrome / Windows

---

## Preconditions

1. User is logged in as `standard_user`.
2. At least one product is added to the shopping cart.

---

## Test Cases

### TC-CH-001: Verify successful checkout information submission

**Steps:**
1. Open the shopping cart.
2. Click Checkout.
3. Enter First Name: Test.
4. Enter Last Name: User.
5. Enter Postal Code: 12345.
6. Click Continue.

**Expected Result:**

The Checkout: Overview page is displayed.

**Status:** Pass

---

### TC-CH-002: Verify First Name validation

**Steps:**
1. Open the Checkout: Your Information page.
2. Leave First Name empty.
3. Fill in the other required fields.
4. Click Continue.

**Expected Result:**

The application displays a validation error for the missing First Name.

**Status:** Pass

---

### TC-CH-003: Verify Last Name validation

**Steps:**
1. Open the Checkout: Your Information page.
2. Enter First Name.
3. Leave Last Name empty.
4. Enter Postal Code.
5. Click Continue.

**Expected Result:**

The application displays a validation error for the missing Last Name.

**Status:** Pass

---

### TC-CH-004: Verify Postal Code validation

**Steps:**
1. Open the Checkout: Your Information page.
2. Enter First Name and Last Name.
3. Leave Postal Code empty.
4. Click Continue.

**Expected Result:**

The application displays a validation error for the missing Postal Code.

**Status:** Pass

---

### TC-CH-005: Verify validation when all fields are empty

**Steps:**
1. Open the Checkout: Your Information page.
2. Leave all fields empty.
3. Click Continue.

**Expected Result:**

The application displays a validation error for the missing First Name.

**Status:** Pass

---

### TC-CH-006: Verify Cancel button behavior

**Steps:**
1. Open the shopping cart containing a product.
2. Click Checkout.
3. Click Cancel.
4. Observe the page and shopping cart.

**Expected Result:**

The user is redirected to the Your Cart page. Previously added products remain in the cart.

**Status:** Pass

---

## Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 6 |
| Passed | 6 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
