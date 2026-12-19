# Inventory Page — Test Cases

## Project Information

- **Project:** SauceDemo
- **Module:** Product Inventory
- **URL:** https://www.saucedemo.com/
- **Test Type:** Functional Testing, UI Testing
- **Environment:** Google Chrome / Windows

---

## Preconditions

1. User is logged in as `standard_user`.
2. The Products page is displayed.
3. The shopping cart is empty.

---

## Test Cases

### TC-INV-001: Verify the number of products

**Steps:**
1. Open the Products page.
2. Count the displayed products.

**Expected Result:**

Six products are displayed.

**Status:** Pass

---

### TC-INV-002: Verify product names

**Steps:**
1. Open the Products page.
2. Check the names of all displayed products.

**Expected Result:**

Each product has a visible name.

**Status:** Pass

---

### TC-INV-003: Verify product descriptions

**Steps:**
1. Open the Products page.
2. Check the descriptions of all products.

**Expected Result:**

Each product has a visible description.

**Status:** Pass

---

### TC-INV-004: Verify product prices

**Steps:**
1. Open the Products page.
2. Check the prices of all products.

**Expected Result:**

Each product has a visible price.

**Status:** Pass

---

### TC-INV-005: Verify product images

**Steps:**
1. Open the Products page.
2. Check the images of all products.

**Expected Result:**

Each product displays its corresponding image.

**Status:** Pass

---

### TC-INV-006: Verify Add to cart buttons

**Steps:**
1. Open the Products page.
2. Check the availability of the Add to cart button for each product.

**Expected Result:**

Each product has an available Add to cart button.

**Status:** Pass

---

### TC-INV-007: Verify Add to cart button behavior

**Steps:**
1. Select any product.
2. Click Add to cart.
3. Observe the button.

**Expected Result:**

The Add to cart button changes to Remove.

**Status:** Pass

---

### TC-INV-008: Verify cart counter

**Steps:**
1. Open the Products page.
2. Click Add to cart for one product.
3. Observe the cart counter.

**Expected Result:**

The cart counter displays 1.

**Status:** Pass

---

## Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 8 |
| Passed | 8 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
