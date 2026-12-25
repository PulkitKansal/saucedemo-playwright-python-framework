# SauceDemo – Framework Architecture

## 1. Architecture Overview

The SauceDemo automation framework is developed using Python, Playwright and Pytest.

It follows the Page Object Model (POM) design pattern to separate test scenarios from page-level interactions.

The architecture focuses on:

- Reusability
- Maintainability
- Readability
- Scalability
- Reliable browser automation
- Centralised test configuration

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and test management |
| Pytest-HTML | HTML test reporting |
| Page Object Model | Automation framework design pattern |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Actions | Continuous Integration |

## 3. Framework Folder Structure

```text
saucedemo-python-complete/
│
├── .github/
│   └── workflows/
│       └── playwright-tests.yml
│
├── pages/
│   ├── __init__.py
│   ├── app.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_authentication.py
│   ├── test_inventory_products.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_navigation_session.py
│
├── test-data/
│
├── docs/
│   ├── test-cases.md
│   ├── framework-architecture.md
│   └── execution-guide.md
│
├── reports/
│   └── sample-report.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 4. Page Object Model Implementation

The framework uses separate page classes to encapsulate the interactions and elements associated with individual application pages.

### Base Page

File: `pages/base_page.py`

Provides reusable page-level functionality and common locator or assertion helpers.

### Login Page

File: `pages/login_page.py`

Responsible for:

- Opening the login page
- Entering username and password
- Submitting login credentials
- Reading authentication error messages

### Inventory Page

File: `pages/inventory_page.py`

Responsible for:

- Verifying inventory page loading
- Retrieving product names and prices
- Sorting products
- Adding and removing products
- Opening product details

### Cart Page

File: `pages/cart_page.py`

Responsible for:

- Opening the shopping cart
- Retrieving cart items
- Removing products from the cart

### Checkout Page

File: `pages/checkout_page.py`

Responsible for:

- Starting checkout
- Entering customer information
- Navigating to checkout summary
- Completing an order

### Application Class

File: `pages/app.py`

Acts as a central application object that brings the individual page objects together and provides common application-level operations such as login and logout.

## 5. Test Configuration and Fixtures

File: `conftest.py`

Pytest fixtures provide reusable browser and application setup.

The framework uses:

- Session-scoped settings
- Function-scoped browser setup
- Browser context and page creation
- Application fixture
- Logged-in user fixture

The browser can be configured using command-line options.

Supported browser choices:

- Chromium
- Firefox
- WebKit

Headed and headless execution are supported.

## 6. Test Layer

The `tests/` directory contains the automated test scenarios.

Tests are organised by application functionality:

| Test Module | Responsibility |
|---|---|
| test_authentication.py | Authentication and login validation |
| test_inventory_products.py | Product listing, sorting and details |
| test_cart.py | Cart operations |
| test_checkout.py | Checkout process and validations |
| test_navigation_session.py | Navigation and session management |

Test logic uses page objects instead of duplicating page interactions in every test.

## 7. Execution Flow

The general execution flow is:

1. Pytest discovers the test cases.
2. Pytest loads the configuration and fixtures.
3. Playwright starts the selected browser.
4. Browser context and page are created.
5. Application page objects are initialised.
6. Tests execute the required application workflows.
7. Assertions validate actual application behaviour.
8. Browser resources are cleaned up.
9. Pytest generates execution results and HTML reports when reporting is enabled.

## 8. Reporting and Debugging

The framework supports HTML reporting through Pytest-HTML.

Reports can provide:

- Test execution status
- Passed and failed tests
- Failure information
- Execution duration

Failure screenshots and Playwright traces can also be retained when configured in the framework.

## 9. Configuration Management

The framework supports:

- Environment-based configuration using `.env`
- Configurable application base URL
- Configurable browser selection
- Headed or headless execution
- Centralised test settings

Sensitive values should be stored locally and excluded from version control.

## 10. Design Benefits

The architecture provides:

- Separation of test logic and page interactions
- Reusable page methods
- Centralised browser configuration
- Easier maintenance when application locators change
- Clear organisation of functional test coverage
- A foundation for future API testing and CI/CD expansion

## 11. Future Enhancements

Potential improvements include:

- API testing integration
- Parallel execution
- Advanced test data management
- Enhanced logging
- Allure reporting
- CI/CD quality gates
- Cross-browser execution in CI
- Improved test tagging and test selection
