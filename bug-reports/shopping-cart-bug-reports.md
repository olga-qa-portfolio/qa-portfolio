# Shopping Cart Bug Reports

## Project Information

- **Project:** SauceDemo
- **Module:** Shopping Cart / Checkout
- **URL:** https://www.saucedemo.com/
- **Test Type:** Functional Testing
- **Environment:** Google Chrome / Windows

---

## BUG-002: User can successfully place an order with an empty shopping cart

- **Severity:** High
- **Priority:** High
- **Environment:** Google Chrome / Windows
- **Preconditions:** User is logged in as `standard_user`. Shopping cart is empty.

**Steps to Reproduce:**

1. Open https://www.saucedemo.com/.
2. Log in using `standard_user` / `secret_sauce`.
3. Make sure the shopping cart is empty.
4. Open the shopping cart.
5. Click Checkout.
6. Enter First Name, Last Name and Zip/Postal Code.
7. Click Continue.
8. Click Finish.

**Expected Result:**

The application should prevent checkout with an empty shopping cart. The user should not be able to place an order without products.

**Actual Result:**

The application allows the user to proceed through all checkout steps and successfully place an order with an empty shopping cart.

**Attachments:**
- Screenshots:
  
[BUG-002-empty-cart.png](screenshots/BUG-002-empty-cart.png)
  
[BUG-002-checkout-overview.png](screenshots/BUG-002-checkout-overview.png)

[BUG-002-order-confirmation.png](screenshots/BUG-002-order-confirmation.png)

**Status:** New
