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

## Product Sorting — Test Cases

### Preconditions

1. User is logged in as `standard_user`.
2. The Products page is displayed.
3. All six products are visible.

### TC-SORT-001: Sort products by Name (A to Z)

**Steps:**
1. Open the sorting dropdown.
2. Select `Name (A to Z)`.
3. Check the order of product names.

**Expected Result:**

Products are displayed in alphabetical order from A to Z.

**Status:** Pass

---

### TC-SORT-002: Sort products by Name (Z to A)

**Steps:**
1. Open the sorting dropdown.
2. Select `Name (Z to A)`.
3. Check the order of product names.

**Expected Result:**

Products are displayed in reverse alphabetical order from Z to A.

**Status:** Pass

---

### TC-SORT-003: Sort products by Price (low to high)

**Steps:**
1. Open the sorting dropdown.
2. Select `Price (low to high)`.
3. Check the order of product prices.

**Expected Result:**

Products are displayed from the lowest price to the highest price.

**Status:** Pass

---

### TC-SORT-004: Sort products by Price (high to low)

**Steps:**
1. Open the sorting dropdown.
2. Select `Price (high to low)`.
3. Check the order of product prices.

**Expected Result:**

Products are displayed from the highest price to the lowest price.

**Status:** Pass

---

## Updated Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 12 |
| Passed | 12 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
