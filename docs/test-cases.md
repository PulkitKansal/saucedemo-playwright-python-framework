# SauceDemo – Test Case Documentation

## 1. Project Overview

This document describes the functional UI test scenarios automated for the SauceDemo application using Python, Playwright and Pytest.

The framework follows the Page Object Model (POM) design pattern to maintain reusable page interactions and separate test logic from UI implementation.

## 2. Test Coverage

| Module | Coverage |
|---|---|
| Authentication | Valid login, invalid login, locked-out user and login controls |
| Inventory | Product listing, sorting, product details and product interactions |
| Shopping Cart | Add products, remove products, cart badge and cart navigation |
| Checkout | Customer information, validation, order summary and order completion |
| Navigation | Sidebar, logout, session and direct URL navigation |

## 3. Authentication Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC_AUTH_001 | Login with standard user | User reaches inventory page |
| TC_AUTH_002 | Login with valid demo personas | Inventory page loads |
| TC_AUTH_003 | Login with locked-out user | Appropriate error is displayed |
| TC_AUTH_004 | Login with invalid credentials | Login is rejected |
| TC_AUTH_005 | Submit empty login fields | Validation error is displayed |
| TC_AUTH_006 | Dismiss login error | Error message disappears |
| TC_AUTH_007 | Verify password field | Password is masked |
| TC_AUTH_008 | Verify login page controls | Username, password and login controls are visible |

## 4. Inventory Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC_INV_001 | Verify inventory product count | Six products are displayed |
| TC_INV_002 | Sort products A to Z | Products appear alphabetically |
| TC_INV_003 | Sort products Z to A | Products appear in reverse alphabetical order |
| TC_INV_004 | Sort products by price low to high | Prices appear in ascending order |
| TC_INV_005 | Sort products by price high to low | Prices appear in descending order |
| TC_INV_006 | Open product details | Product information is displayed |
| TC_INV_007 | Open and close individual product details | User returns to inventory |
| TC_INV_008 | Verify initial cart badge | Cart badge is absent when empty |
| TC_INV_009 | Add product from inventory | Add button changes to Remove |
| TC_INV_010 | Add product from detail page | Product is added to cart |

## 5. Shopping Cart Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC_CART_001 | Add one product | Cart contains one product |
| TC_CART_002 | Add multiple products | Cart contains all selected products |
| TC_CART_003 | Remove product from inventory | Product is removed from cart |
| TC_CART_004 | Remove product from cart page | Product is removed |
| TC_CART_005 | Verify cart badge updates | Badge reflects current item count |
| TC_CART_006 | Continue shopping | User returns to inventory |
| TC_CART_007 | Navigate between inventory and cart | Cart contents are retained |
| TC_CART_008 | Checkout from empty cart | Checkout information page opens |

## 6. Checkout Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC_CHK_001 | Complete checkout with valid details | Order confirmation is displayed |
| TC_CHK_002 | Submit without first name | First Name validation error |
| TC_CHK_003 | Submit without last name | Last Name validation error |
| TC_CHK_004 | Submit without postal code | Postal Code validation error |
| TC_CHK_005 | Submit all customer fields empty | First Name validation error |
| TC_CHK_006 | Enter valid non-empty customer values | User proceeds to checkout summary |
| TC_CHK_007 | Verify checkout summary | Subtotal, tax and total are consistent |
| TC_CHK_008 | Cancel checkout information | User returns to cart |
| TC_CHK_009 | Cancel checkout overview | User returns to inventory |
| TC_CHK_010 | Verify order confirmation action | Back Home action is available |

## 7. Navigation and Session Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC_NAV_001 | Open navigation menu | Expected menu links are displayed |
| TC_NAV_002 | Logout from application | User returns to login page |
| TC_NAV_003 | Attempt browser back after logout | Protected inventory remains inaccessible |
| TC_NAV_004 | Reset application state | Cart state is cleared |
| TC_NAV_005 | Select inventory sidebar link | User remains on inventory page |
| TC_NAV_006 | Select About link | External Sauce Labs website opens |
| TC_NAV_007 | Open inventory URL without login | User is redirected to login |
| TC_NAV_008 | Open cart URL without login | User is redirected to login |

## 8. Test Execution

Tests are executed using Pytest and Playwright.

Run the complete suite:

```bash
pytest
```

Run tests with a visible browser:

```bash
pytest --headed --browser=chromium
```

Generate an HTML execution report:

```bash
pytest --headed --browser=chromium --html=reports/saucedemo-report.html --self-contained-html
```

## 9. Test Results

Execution results should be updated using the latest verified test run.

| Metric | Result |
|---|---|
| Total automated tests | 59 |
| Passed | Update after verified execution |
| Failed | Update after verified execution |
| Errors | Update after verified execution |

## 10. Scope and Notes

- Tests cover the main e-commerce user journeys.
- Demo personas are included for authentication and application behaviour testing.
- Test results are environment-dependent and should be validated against the current SauceDemo application.
- HTML reports provide detailed execution evidence.
