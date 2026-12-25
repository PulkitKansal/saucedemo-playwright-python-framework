# SauceDemo – Automation Framework Execution Guide

## 1. Prerequisites

Before executing the framework, ensure the following tools are installed:

| Tool | Requirement |
|---|---|
| Python | 3.12 or compatible version |
| pip | Python package manager |
| Git | Version control |
| Visual Studio Code | Recommended IDE |
| Playwright | Browser automation |
| Chromium | Browser for UI execution |

Python download: https://www.python.org/downloads/

Git download: https://git-scm.com/downloads

## 2. Clone the Repository

Clone the repository:

```bash
git clone https://github.com/PulkitKansal/saucedemo-playwright-python-framework.git
```

Navigate into the project:

```bash
cd saucedemo-playwright-python-framework
```

## 3. Create a Virtual Environment

For Windows:

```powershell
python -m venv .venv
```

Activate the environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate again:

```powershell
.\.venv\Scripts\Activate.ps1
```

## 4. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Install the Chromium browser:

```bash
playwright install chromium
```

To install all supported Playwright browsers:

```bash
playwright install
```

## 5. Environment Configuration

The framework supports environment-based configuration.

If required, create a local `.env` file using `.env.example` as a reference.

Example:

```env
BASE_URL=https://www.saucedemo.com
PASSWORD=secret_sauce
```

Do not commit `.env` or other files containing credentials to GitHub.

## 6. Execute Automated Tests

Run the complete test suite:

```bash
pytest
```

Run tests with a visible browser:

```bash
pytest --headed --browser=chromium
```

Run tests in headless mode:

```bash
pytest --browser=chromium
```

Run a specific test module:

```bash
pytest tests/test_authentication.py
```

Run tests with verbose output:

```bash
pytest -v
```

## 7. Generate HTML Test Reports

Create the reports directory if it does not exist:

```powershell
New-Item -ItemType Directory -Force reports
```

Execute the tests and generate a self-contained HTML report:

```bash
pytest --headed --browser=chromium --html=reports/saucedemo-report.html --self-contained-html
```

The generated report is available at:

```text
reports/saucedemo-report.html
```

Open the report:

```powershell
Start-Process ".\reports\saucedemo-report.html"
```

Note: Each execution using the same report path overwrites the previous report.

## 8. Execute Tests by Module

Authentication:

```bash
pytest tests/test_authentication.py
```

Inventory:

```bash
pytest tests/test_inventory_products.py
```

Shopping cart:

```bash
pytest tests/test_cart.py
```

Checkout:

```bash
pytest tests/test_checkout.py
```

Navigation and session:

```bash
pytest tests/test_navigation_session.py
```

## 9. Browser Configuration

The framework supports the following browser options:

| Browser | Command |
|---|---|
| Chromium | `pytest --browser=chromium` |
| Firefox | `pytest --browser=firefox` |
| WebKit | `pytest --browser=webkit` |

Ensure the required browser binaries are installed before execution.

## 10. Troubleshooting

### Python command not recognised

Verify Python installation:

```powershell
python --version
```

### Playwright browser executable not found

Install the required browser:

```powershell
playwright install chromium
```

### Pytest command not recognised

Ensure the virtual environment is activated and dependencies are installed:

```powershell
python -m pip install -r requirements.txt
```

You can also execute:

```powershell
python -m pytest
```

### PowerShell blocks virtual environment activation

Use a process-level execution policy:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the virtual environment again.

## 11. Test Evidence and Reporting

The framework uses Pytest execution output and HTML reporting to provide visibility into test results.

Generated reports and failure diagnostics should be reviewed after execution.

The committed sample report, when available, provides an example of the framework's reporting output.

## 12. Continuous Integration

The framework can be integrated with GitHub Actions to execute tests automatically on code pushes and pull requests.

CI execution can run in headless mode and retain HTML reports as workflow artifacts.

