# Test Execution Report — SauceDemo

## 1. Project Information

| Field | Details |
|---|---|
| Project | SauceDemo |
| Application | https://www.saucedemo.com/ |
| Test Type | Manual Testing |
| Test Level | Web Application Testing |
| Test Environment | Web Browser |
| Test Account | standard_user |
| Report Status | In Progress |

## 2. Testing Scope

The following modules were tested:

- Login
- Inventory
- Product Sorting
- Shopping Cart
- Checkout

Testing included functional checks, input validation, navigation, shopping cart operations, sorting and the end-to-end checkout process.

## 3. Test Execution Summary

The following statistics include modules with confirmed execution results.

| Module | Total | Passed | Failed | Blocked | Not Run |
|---|---:|---:|---:|---:|---:|
| Inventory and Sorting | 12 | 12 | 0 | 0 | 0 |
| Shopping Cart | 7 | 6 | 1 | 0 | 0 |
| Checkout | 7 | 7 | 0 | 0 | 0 |
| **Total** | **26** | **25** | **1** | **0** | **0** |

## 4. Defects Found

### BUG-001 — Product images do not match product names

- **Module:** Inventory
- **Severity:** Medium
- **Priority:** Medium
- **Environment:** SauceDemo
- **Test Account:** problem_user

**Description:**

Product images do not correspond to product names. Some product images are repeated.

**Expected Result:**

Each product should display its correct image.

**Actual Result:**

Product images are incorrect and repeated when using problem_user.

**Control Check:**

The same issue was not observed with standard_user.

### BUG-002 — User can place an order with an empty shopping cart

- **Module:** Shopping Cart / Checkout
- **Severity:** High
- **Priority:** High
- **Status:** New

**Description:**

The application allows the user to complete checkout and place an order without adding any products to the shopping cart.

**Expected Result:**

The application should prevent checkout when the shopping cart is empty.

**Actual Result:**

The user can proceed through checkout and successfully complete an order with an empty cart.

## 5. End-to-End Testing

The complete checkout process was tested successfully:

1. Add a product to the shopping cart.
2. Open the shopping cart.
3. Proceed to checkout.
4. Enter customer information.
5. Verify the order overview.
6. Finish the order.
7. Verify the order confirmation page.
8. Return to the inventory page.

**Result:** Passed.

## 6. Testing Conclusion

Manual testing of the SauceDemo web application identified two defects.

Most of the executed test cases passed successfully. However, two functional issues were identified:

- Incorrect product images for problem_user.
- Ability to complete an order with an empty shopping cart.

The successful end-to-end checkout scenario was verified.

Further testing and defect retesting are recommended.

## 7. Attachments

- Test Cases: [test-cases](https://github.com/olga-qa-portfolio/qa-portfolio/tree/main/web-testing/saucedemo/test-cases)
- Bug Reports: [bug-reports](https://github.com/olga-qa-portfolio/qa-portfolio/tree/main/bug-reports)
- Screenshots: [bug-reports/screenshots/](https://github.com/olga-qa-portfolio/qa-portfolio/tree/main/bug-reports/screenshots)

---

**Prepared as part of a Junior QA Engineer portfolio project.**
