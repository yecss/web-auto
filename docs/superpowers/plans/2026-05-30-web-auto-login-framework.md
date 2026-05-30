# Web Auto Login Framework Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a lightweight Playwright-based web automation framework with a login page object and example login tests for the local JPress admin login page.

**Architecture:** Keep the implementation to `Case -> Page -> Driver`, with YAML for config and test data, Loguru for logs, and Allure for raw report output. The framework should be understandable from the file tree alone and avoid unnecessary abstractions.

**Tech Stack:** Python, Pytest, Playwright sync API, Allure Pytest, PyYAML, Loguru

---

## File Structure

- Create: `C:\Users\yecss\Downloads\web-auto\.gitignore`
- Create: `C:\Users\yecss\Downloads\web-auto\README.md`
- Create: `C:\Users\yecss\Downloads\web-auto\requirements.txt`
- Create: `C:\Users\yecss\Downloads\web-auto\pytest.ini`
- Create: `C:\Users\yecss\Downloads\web-auto\conftest.py`
- Create: `C:\Users\yecss\Downloads\web-auto\cases\login\test_login_success.py`
- Create: `C:\Users\yecss\Downloads\web-auto\cases\login\test_login_fail.py`
- Create: `C:\Users\yecss\Downloads\web-auto\pages\base_page.py`
- Create: `C:\Users\yecss\Downloads\web-auto\pages\login_page.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\driver.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\logger.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\yaml_util.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\screenshot.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\wait.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\common.py`
- Create: `C:\Users\yecss\Downloads\web-auto\config\config.yaml`
- Create: `C:\Users\yecss\Downloads\web-auto\data\login.yaml`

### Task 1: Create project configuration and ignore rules

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\.gitignore`
- Create: `C:\Users\yecss\Downloads\web-auto\requirements.txt`
- Create: `C:\Users\yecss\Downloads\web-auto\pytest.ini`

- [ ] **Step 1: Write the failing expectation by defining required project metadata files**

```text
Need these files present:
- .gitignore
- requirements.txt
- pytest.ini
```

- [ ] **Step 2: Verify the files are currently missing**

Run: `Get-ChildItem`
Expected: files above are not present in the project root

- [ ] **Step 3: Write minimal configuration files**

```ini
[pytest]
testpaths = cases
python_files = test_*.py
addopts = -v --alluredir=reports/allure-results
```

```text
pytest
pytest-playwright
playwright
allure-pytest
pyyaml
loguru
```

- [ ] **Step 4: Verify the files exist**

Run: `Get-ChildItem`
Expected: `.gitignore`, `requirements.txt`, and `pytest.ini` are present

### Task 2: Add YAML/config/logging utilities

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\utils\yaml_util.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\common.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\logger.py`
- Create: `C:\Users\yecss\Downloads\web-auto\config\config.yaml`

- [ ] **Step 1: Write a failing config test target mentally**

```python
config = load_yaml("config/config.yaml")
assert config["admin_login_url"] == "http://localhost:8080/admin/login"
```

- [ ] **Step 2: Verify there is no config loader yet**

Run: `Get-ChildItem utils, config`
Expected: required files do not yet exist

- [ ] **Step 3: Write minimal YAML loading and path utilities**

```python
def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}
    return data
```

- [ ] **Step 4: Verify loader targets align with config values**

Run: `Get-Content config\config.yaml`
Expected: contains `admin_login_url: http://localhost:8080/admin/login`

### Task 3: Add Playwright base page and driver wrapper

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\pages\base_page.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\driver.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\wait.py`
- Create: `C:\Users\yecss\Downloads\web-auto\utils\screenshot.py`

- [ ] **Step 1: Write a failing usage example**

```python
page = driver_manager.new_page()
base_page = BasePage(page, timeout=10000)
base_page.goto("http://localhost:8080/admin/login")
```

- [ ] **Step 2: Verify these abstractions do not exist**

Run: `Get-ChildItem pages, utils`
Expected: no `base_page.py` or `driver.py`

- [ ] **Step 3: Write minimal browser lifecycle and base page helpers**

```python
class BasePage:
    def goto(self, url: str) -> None: ...
    def fill(self, selector: str, value: str) -> None: ...
    def click(self, selector: str) -> None: ...
    def wait_url(self, pattern: str) -> None: ...
```

- [ ] **Step 4: Verify the helper surface matches login workflow needs**

Run: `Get-Content pages\base_page.py`
Expected: methods for navigation, fill, click, wait, text, screenshot

### Task 4: Add login page object and data files

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\pages\login_page.py`
- Create: `C:\Users\yecss\Downloads\web-auto\data\login.yaml`

- [ ] **Step 1: Write the failing login intent**

```python
login_page.open()
login_page.login("user", "bad-pass")
login_page.assert_stay_on_login()
```

- [ ] **Step 2: Verify there is no login page object yet**

Run: `Get-ChildItem pages, data`
Expected: no `login_page.py` or `login.yaml`

- [ ] **Step 3: Write minimal page object around provided selectors**

```python
username_input = 'input[name="user"]'
password_input = 'input[name="pwd"]'
submit_button = 'button[type="submit"]'
```

- [ ] **Step 4: Verify selectors match supplied HTML**

Run: manual inspection against provided source
Expected: selector names align exactly with HTML attributes

### Task 5: Add fixtures and login tests

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\conftest.py`
- Create: `C:\Users\yecss\Downloads\web-auto\cases\login\test_login_success.py`
- Create: `C:\Users\yecss\Downloads\web-auto\cases\login\test_login_fail.py`

- [ ] **Step 1: Write the failing tests first**

```python
def test_login_fail(login_page, login_test_data):
    login_page.open()
    login_page.login(login_test_data["username"], login_test_data["password"])
    login_page.assert_stay_on_login()
```

- [ ] **Step 2: Run the targeted tests to verify initial failure**

Run: `pytest cases/login -v`
Expected: FAIL because fixtures or page objects are missing

- [ ] **Step 3: Write minimal fixtures and tests**

```python
@pytest.fixture
def login_page(page, config_data):
    return LoginPage(page, config_data)
```

- [ ] **Step 4: Run the targeted tests again**

Run: `pytest cases/login/test_login_fail.py -v`
Expected: failure test is executable; success test may skip if credentials are blank

### Task 6: Add README and verify end-to-end structure

**Files:**
- Create: `C:\Users\yecss\Downloads\web-auto\README.md`

- [ ] **Step 1: Write the failing documentation expectation**

```text
README must tell the user how to install Playwright, run pytest, and generate Allure reports.
```

- [ ] **Step 2: Verify README is missing**

Run: `Get-ChildItem`
Expected: no `README.md`

- [ ] **Step 3: Write minimal run instructions**

```bash
pip install -r requirements.txt
playwright install
pytest
allure serve reports/allure-results
```

- [ ] **Step 4: Run full verification**

Run: `pytest cases/login -v`
Expected: invalid-login test runs; valid-login test skips or passes depending on configured credentials

## Self-Review

- Spec coverage: directory layout, config, utilities, page objects, login tests, logging, and reporting are all mapped to tasks above.
- Placeholder scan: no `TODO` or `TBD` markers remain in the plan.
- Type consistency: `LoginPage`, `BasePage`, YAML loader, fixtures, and test names use consistent names throughout.
