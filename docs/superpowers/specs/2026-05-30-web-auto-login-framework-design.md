# Web Auto Login Framework Design

## Goal

Build a small, maintainable web automation framework around `Pytest + Playwright + Allure + YAML + Loguru`, and provide a working login example for `http://localhost:8080/admin/login`.

## Scope

This design covers:

- Project directory layout
- Shared Playwright page abstraction
- Login page object
- YAML-based configuration and test data
- Pytest fixtures
- Example login tests
- Allure report output conventions

This design does not cover:

- Session reuse across suites
- Parallel execution strategy
- CI integration
- Complex environment switching

## Architecture

The framework keeps only three layers:

`Case -> Page -> Driver`

The purpose is to avoid over-design for a small or medium-sized automation project. Business assertions live in test cases, page interactions live in page objects, and browser lifecycle setup lives in shared utilities and fixtures.

## Directory Layout

```text
web-auto/
├── cases/
│   └── login/
├── config/
├── data/
├── docs/
│   └── superpowers/
│       ├── plans/
│       └── specs/
├── logs/
├── pages/
├── reports/
│   ├── allure-report/
│   └── allure-results/
├── utils/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

## Components

### Base Page

`pages/base_page.py` wraps Playwright sync API operations:

- `goto`
- `click`
- `fill`
- `wait_visible`
- `wait_url`
- `locator_text`
- `screenshot`

This keeps page objects compact and avoids repeating timeout and logging logic.

### Login Page

`pages/login_page.py` contains only login-related selectors and actions.

Selectors are based on the provided HTML:

- Username: `input[name="user"]`
- Password: `input[name="pwd"]`
- Submit: `button[type="submit"]`

Success is determined by URL navigation to `/admin/index`.
Failure is determined by remaining on `/admin/login`.

### Driver and Fixtures

`utils/driver.py` creates Playwright browser, context, and page instances using config values.

`conftest.py` exposes only shared fixtures:

- `config_data`
- `playwright_driver`
- `page`
- `login_page`

No business workflow logic will be moved into `conftest.py`.

### Data and Config

`config/config.yaml` stores runtime configuration:

- `base_url`
- `admin_login_url`
- `browser`
- `headless`
- `timeout`
- optional credentials

`data/login.yaml` stores test data for success and failure scenarios.

### Reporting and Logging

`pytest.ini` points Allure raw output to `reports/allure-results`.

`utils/logger.py` configures Loguru to write runtime logs into `logs/`.

## Test Strategy

The first example suite covers:

- Successful login
- Failed login with invalid credentials

Because valid local credentials are not yet provided, the success test will skip when username or password is blank. This keeps the framework runnable without hardcoding unknown credentials.

## Error Handling

- All page interactions use explicit waits or Playwright built-in wait behavior.
- Screenshots are saved on demand into `reports/screenshots/`.
- Missing YAML files or keys raise clear exceptions instead of returning silent defaults.

## Tradeoffs

### Recommended

Use direct page-object selectors and thin shared utilities.

Why:

- fastest to understand
- lowest maintenance cost
- consistent with the requested architecture

### Rejected

Add repository/service layers.

Why rejected:

- no current business complexity justifies them
- increases file count and indirection
- conflicts with the approved lightweight design

## Validation Criteria

The framework is acceptable when:

- project structure matches the approved architecture
- login selectors match the provided HTML
- `pytest` can discover the login cases
- failure case is runnable immediately
- success case becomes runnable after filling valid credentials
- Allure and logging configuration are documented
