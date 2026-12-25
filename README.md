# SauceDemo — Complete Python + Playwright UI Automation Framework

![Playwright CI](https://github.com/PulkitKansal/saucedemo-playwright-python-framework/actions/workflows/python-playwright.yml/badge.svg?branch=main)

**Python | Playwright | Pytest | Page Object Model | GitHub Actions**

A portfolio-ready, page-object-based regression suite for the public SauceDemo demo store. It focuses on user-visible behaviour: authentication, product catalogue, sorting, product details, cart, checkout, order confirmation, menu actions, logout and route protection.

> **Scope note:** SauceDemo is a demonstration storefront, not a full production commerce system. This repository automates the functionality exposed by its UI. It does not claim to test internal services, real payment processing, production security controls, or every possible implementation-level edge case. The public demo can change; selectors and expected behaviour may need maintenance.

## Stack
- Python 3.10+
- Playwright sync API
- pytest, pytest-html, pytest-xdist
- Page Object Model
- GitHub Actions: Chromium, Firefox and WebKit matrix

## User profiles
| Username | Expected use |
|---|---|
| `standard_user` | Main happy-path regression |
| `locked_out_user` | Login denial |
| `problem_user` | UI/interaction defect persona; some product-specific flows may behave abnormally |
| `performance_glitch_user` | Slow-response persona |
| `error_user` | Error-oriented persona |
| `visual_user` | Visual defect persona |

Password for demo accounts: `secret_sauce`.

## Windows 11 setup
Open PowerShell in this folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

If PowerShell blocks activation, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run tests

```powershell
# Entire Chromium suite
pytest

# Visible browser
pytest --headed

# Run a browser of choice (install it first)
playwright install firefox
pytest --browser=firefox
playwright install webkit
pytest --browser=webkit

# By feature
pytest -m auth
pytest -m inventory
pytest -m cart
pytest -m checkout
pytest -m navigation
pytest -m edge
pytest -m smoke

# HTML report
pytest --html=reports/saucedemo-report.html --self-contained-html

# Parallel execution (optional)
pytest -n auto
```

Override the target URL:

```powershell
pytest --base-url=https://www.saucedemo.com
```

## Coverage included
- Authentication: valid demo personas, locked user, invalid credentials, blank fields, error dismissal, password masking and login controls.
- Inventory: product count and names, ascending/descending name sort, ascending/descending price sort, all product detail pages, detail navigation, add-to-cart from detail.
- Cart: one/multiple products, badge count, add/remove from inventory and cart, continue shopping, cart state across navigation, empty-cart checkout entry.
- Checkout: successful order, required-field errors, boundary-ish non-empty values, item subtotal, tax/total arithmetic, cancel from both checkout stages, confirmation and return to products.
- Navigation/session: menu links, logout, reset app state, direct protected-route access and back navigation after logout.

See `test-data/test-cases.csv` for the traceable scenario catalogue.

## Project structure

```text
pages/                  Page Object Model and app facade
tests/                  Feature-based pytest test suites
test-data/              Test case catalogue
.github/workflows/      Cross-browser CI workflow
conftest.py              Browser, URL and app fixtures
pytest.ini               Markers and pytest configuration
requirements.txt         Python dependencies
```

## Test design and limitations
- Tests are independent and create a fresh browser context per test.
- Main functional assertions use stable `data-test` selectors where available.
- Some structural selectors (e.g. `.inventory_item`) are used where SauceDemo does not expose a test attribute.
- The suite is not a load/performance benchmark. `performance_glitch_user` is a demo persona, not a performance measurement.
- Visual-user and problem-user defects are intentionally not treated as blanket pass/fail assertions; their behaviour requires dedicated expected-defect baselines.
- The external About link test depends on the destination remaining reachable and opening a popup.
- Public demo availability, throttling, browser compatibility and site changes can affect results.

## Recommended next enhancements
1. Add accessibility checks with axe-core.
2. Add visual regression snapshots with Playwright screenshots.
3. Add request/response observation and console-error checks.
4. Add defect-baseline tests for `problem_user`, `error_user` and `visual_user` rather than assuming identical behaviour to `standard_user`.
5. Publish the HTML report as a GitHub Actions artifact and add a README badge.

## Portfolio description
**SauceDemo End-to-End UI Automation | Python | Playwright | Pytest | POM | Cross-browser CI**

Designed a maintainable end-to-end automation framework covering authentication, catalogue, cart and checkout workflows, negative validations, session/navigation behaviour, and cross-browser execution through GitHub Actions.
