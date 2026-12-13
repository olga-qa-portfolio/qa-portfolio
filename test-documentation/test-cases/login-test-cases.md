# Login Test Cases

## Project Information

Application: SauceDemo
Module: Login
Testing Type: Functional Testing

## Test Cases

### TC-001 — Successful Login

**Preconditions:**
User is registered.

**Test Data:**
Username: standard_user
Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter username.
3. Enter password.
4. Click Login.

**Expected Result:**
User successfully logs in.

**Priority:** High

**Status:** Not Run




### TC-002 — Login with incorrect password

**Preconditions:**
User is registered.

**Test Data:**
Username: standard_user
Password: secret_sauce1

**Steps:**
1. Open login page.
2. Enter username.
3. Enter password.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-003 — Login with incorrect username

**Preconditions:**
User is registered.

**Test Data:**
Username: standard_user1
Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter username.
3. Enter password.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-004 — Login with empty username

**Preconditions:**
User is registered.

**Test Data:**
Password: secret_sauce

**Steps:**
1. Open login page.
2. Leave username input field empty.
3. Enter password.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-005 — Login with empty password

**Preconditions:**
User is registered.

**Test Data:**
Username: standard_user1

**Steps:**
1. Open login page.
2. Enter username.
3. Leave password input field empty.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-006 — Login with both fields empty

**Preconditions:**
User is registered.


**Steps:**
1. Open login page.
2. Leave username input field empty.
3. Leave password input field empty.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-007 — Login with locked-out user

**Preconditions:**
User is registered.

**Test Data:**
Username: locked_out_user
Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter username.
3. Enter password.
4. Click Login.

**Expected Result:**
User does not log in.

**Priority:** High

**Status:** Not Run




### TC-008 — Password field masks entered characters

**Preconditions:**
User is registered.

**Test Data:**
Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter password.

**Expected Result:**
Entered password is not visible.

**Priority:** High

**Status:** Not Run
