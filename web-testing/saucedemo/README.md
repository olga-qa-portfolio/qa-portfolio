# SauceDemo — Web Application Testing

## 1. Project Overview

This project contains practical manual testing of the SauceDemo demo e-commerce web application.

| Field | Details |
|---|---|
| Application | SauceDemo |
| URL | https://www.saucedemo.com/ |
| Testing Type | Manual Testing |
| Testing Level | UI Testing, Functional Testing, Negative Testing |
| Test Environment | Google Chrome, Windows |

## 2. Scope of Testing

The following application modules were tested:

- Login
- Product Inventory
- Product Sorting
- Shopping Cart
- Checkout

Testing covered positive and negative scenarios, input validation, navigation, product management, sorting, cart operations and the complete checkout process.

## 3. Test Documentation

### Test Cases

- [Login Test Cases](../../test-documentation/test-cases/login-test-cases.md)
- [Inventory Test Cases](test-cases/inventory-test-cases.md)
- [Shopping Cart Test Cases](test-cases/shopping-cart-test-cases.md)
- [Checkout Test Cases](test-cases/checkout-test-cases.md)

### Bug Reports

- [Login Bug Reports — BUG-001](../../bug-reports/login-bug-reports.md)
- [Shopping Cart Bug Reports — BUG-002](../../bug-reports/shopping-cart-bug-reports.md)

### Test Execution Report

- [Test Execution Report](test-reports/test-execution-report.md)

### Test Evidence

- [Screenshots](../../bug-reports/screenshots/)

## 4. Test Execution Summary

Confirmed execution results for Inventory, Product Sorting, Shopping Cart and Checkout:

| Metric | Result |
|---|---:|
| Total Test Cases | 26 |
| Passed | 25 |
| Failed | 1 |
| Blocked | 0 |
| Not Run | 0 |

## 5. Defects Found

Two defects were identified during testing:

- **BUG-001:** Product images do not match product names when using `problem_user`.
- **BUG-002:** User can successfully place an order with an empty shopping cart.

Detailed information is available in the Bug Reports section.

## 6. End-to-End Testing

The complete checkout process was successfully tested, including adding a product to the cart, entering customer information, reviewing the order, completing the purchase and returning to the inventory page.

**Result: Passed.**

## 7. Project Status

Testing execution: Completed.

Documentation: Available in the repository.

---

**Prepared as part of a Junior Manual QA Engineer portfolio.**
