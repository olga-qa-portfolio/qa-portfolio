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
- User successfully logs in.
- The inventory page is opened.
- Products are visible.

**Priority:** High

**Status:** Not Run

-------------------------------------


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
- User remains on the login page.
- An appropriate error message is displayed.
- The inventory page is not opened.



**Priority:** High

**Status:** Not Run

-------------------------------------


### TC-003 — Login with incorrect username

**Preconditions:**
User is registered.

**Test Data:**

Username: standard_user1 (Non-existent username)

Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter username. 
3. Enter password.
4. Click Login.

   
Expected Result:
- User remains on the login page.
- An appropriate error message is displayed.
- The inventory page is not opened.


**Priority:** High

**Status:** Not Run


-------------------------------------


### TC-004 — Login with empty username

**Preconditions:**
- SauceDemo login page is opened.
- Application is available.
  
**Test Data:**

Username: (empty)

Password: secret_sauce

**Steps:**
1. Open login page.
2. Leave username input field empty.
3. Enter password.
4. Click Login.

**Expected Result:**
- User remains on the login page.
- An appropriate error message about requiring a username is displayed.
- The inventory page is not opened.

**Priority:** High

**Status:** Not Run

-------------------------------------


### TC-005 — Login with empty password

**Preconditions:**
- SauceDemo login page is opened.
- Application is available.
  
**Test Data:**

Username: standard_user

Password: (empty) 

**Steps:**
1. Open login page.
2. Enter username.
3. Leave password input field empty.
4. Click Login.

**Expected Result:**
- User remains on the login page.
- An appropriate error message about requiring a password is displayed.
- The inventory page is not opened.

**Priority:** High

**Status:** Not Run

-------------------------------------


### TC-006 — Login with both fields empty

**Preconditions:**
- SauceDemo login page is opened.
- Application is available.

  
**Test Data:**

Username: (empty)

Password: (empty)


**Steps:**
1. Open login page.
2. Leave username input field empty.
3. Leave password input field empty.
4. Click Login.

**Expected Result:**
- User remains on the login page.
- An appropriate error message about requiring a username is displayed.
- The inventory page is not opened.

**Priority:** High

**Status:** Not Run

-------------------------------------


### TC-007 — Login with locked-out user

**Preconditions:**
- SauceDemo login page is opened.
- The locked_out_user test account is available.

**Test Data:**

Username: locked_out_user

Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter username for a locked out user.
3. Enter password.
4. Click Login.


Expected Result:
- User remains on the login page.
- An error message indicating that the user is locked out is displayed.
- The inventory page is not opened.


**Priority:** High

**Status:** Not Run

-------------------------------------


### TC-008 — Password field masks entered characters

**Preconditions:**
- SauceDemo login page is opened.
- Application is available.

**Test Data:**

Username: (empty)

Password: secret_sauce

**Steps:**
1. Open login page.
2. Enter password.

**Expected Result:**
- Password characters are masked in the password field.
- The actual password characters are not displayed in plain text.

**Priority:** Medium

**Status:** Not Run
