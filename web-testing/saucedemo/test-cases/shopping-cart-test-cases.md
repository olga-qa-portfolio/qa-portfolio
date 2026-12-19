# Shopping Cart — Test Cases

## Project Information

- **Project:** SauceDemo
- **Module:** Shopping Cart
- **URL:** https://www.saucedemo.com/
- **Test Type:** Functional Testing, UI Testing
- **Environment:** Google Chrome / Windows

---

## Preconditions

1. User is logged in as `standard_user`.
2. Products page is displayed.

---

## Test Cases

### TC-SC-001: Verify shopping cart page

**Steps:**
1. Add a product to the cart.
2. Click the shopping cart icon.

**Expected Result:**

The Your Cart page is displayed.

**Status:** Pass

---

### TC-SC-002: Verify product information in cart

**Steps:**
1. Add a product to the cart.
2. Open the shopping cart.
3. Check the product name, description and price.

**Expected Result:**

The cart displays the correct product information.

**Status:** Pass

---

### TC-SC-003: Remove product from cart

**Steps:**
1. Add a product to the cart.
2. Open the shopping cart.
3. Click Remove.

**Expected Result:**

The selected product is removed from the cart.

**Status:** Pass

---

### TC-SC-004: Verify cart counter

**Steps:**
1. Add two different products to the cart.
2. Check the cart counter.
3. Remove one product.
4. Check the cart counter again.

**Expected Result:**

The cart counter displays 2 after adding two products and 1 after removing one product.

**Status:** Pass

---

### TC-SC-005: Verify Continue Shopping button

**Steps:**
1. Open the shopping cart.
2. Click Continue Shopping.

**Expected Result:**

The user is redirected to the Products page.

**Status:** Pass

---

### TC-SC-006: Verify Checkout navigation

**Steps:**
1. Add a product to the cart.
2. Open the shopping cart.
3. Click Checkout.

**Expected Result:**

The Checkout: Your Information page is displayed.

**Status:** Pass

---

### TC-SC-007: Verify checkout with an empty cart

**Steps:**
1. Make sure the shopping cart is empty.
2. Open the shopping cart.
3. Click Checkout.
4. Enter First Name, Last Name and Zip/Postal Code.
5. Click Continue.
6. Click Finish.

**Expected Result:**

The application should prevent the user from completing an order with an empty shopping cart.

**Actual Result:**

The application allows the user to complete the checkout process and place an order with an empty shopping cart.

**Related Bug:** BUG-002

**Status:** Fail

---

## Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 7 |
| Passed | 6 |
| Failed | 1 |
| Blocked | 0 |
| Not Run | 0 |
