# Login Page Checklist

## Project Information

- **Application:** SauceDemo
- **URL:** https://www.saucedemo.com/
- **Module:** Login
- **Testing Type:** UI Testing, Functional Testing, Negative Testing
- **Document Type:** Checklist
- **Version:** 1.0

## Test Environment

- **Browser:** Google Chrome
- **Operating System:** Windows
- **Test Environment:** Web

## Checklist

| ID | Checkpoint | Expected Result | Status |
|---|---|---|---|
| CHK-001 | Open the login page | Login page is displayed | Pass |
| CHK-002 | Verify the page title | Page title is correct | Pass |
| CHK-003 | Verify the Swag Labs logo | Logo is visible | Pass |
| CHK-004 | Verify the username field | Username field is displayed | Pass |
| CHK-005 | Verify the password field | Password field is displayed | Pass |
| CHK-006 | Verify the Login button | Login button is visible and enabled | Pass |
| CHK-007 | Enter text into the username field | Text can be entered | Pass |
| CHK-008 | Enter text into the password field | Text can be entered | Pass |
| CHK-009 | Verify password masking | Password characters are masked | Pass |
| CHK-010 | Login with valid credentials | User is redirected to the inventory page | Not Run |
| CHK-011 | Login with an incorrect username | Error message is displayed | Not Run |
| CHK-012 | Login with an incorrect password | Error message is displayed | Not Run |
| CHK-013 | Login with an empty username | Validation error is displayed | Not Run |
| CHK-014 | Login with an empty password | Validation error is displayed | Not Run |
| CHK-015 | Login with both fields empty | Validation error is displayed | Not Run |
| CHK-016 | Login with a locked-out user | Locked-out account error is displayed | Not Run |
| CHK-017 | Verify error message visibility | Error message is clearly visible | Not Run |
| CHK-018 | Verify error message close button | Error message can be dismissed | Not Run |
| CHK-019 | Submit the form using the Enter key | Login form is submitted | Not Run |
| CHK-020 | Refresh the login page | Login page is loaded correctly | Not Run |
| CHK-021 | Navigate back to the login page | Login page is displayed correctly | Not Run |
| CHK-022 | Verify login page layout | Form elements are aligned correctly | Not Run |
| CHK-023 | Verify the page at different browser widths | Login form remains usable | Not Run |
| CHK-024 | Verify that password is not displayed in plain text | Password remains masked | Not Run |
| CHK-025 | Verify login after logging out | User can log in again | Not Run |

## Execution Summary

- **Total checks:** 25
- **Passed:** 9
- **Failed:** 0
- **Blocked:** 0
- **Not Run:** 16

## Notes

Actual results and evidence should be added during test execution.

No defects should be reported without reproduction steps and supporting evidence.
