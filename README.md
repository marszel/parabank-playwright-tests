# ParaBank Playwright Tests

End-to-end UI test automation for the public [ParaBank](https://parabank.parasoft.com/parabank/index.htm) demo application, written in Python with Playwright and pytest.

## Tech stack

- Python
- Playwright (sync API)
- pytest with the pytest-playwright plugin

## Project structure

```
pages/        Page Objects (register, login, open account)
tests/        Test suites and shared fixtures (conftest.py)
models.py     Test data (User dataclass)
config.py     Shared configuration
pytest.ini    Pytest and Playwright options
```

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Running tests

```bash
pytest
pytest --headed --slowmo 500    # watch the browser
```

On failure, traces and screenshots are saved to `test-results/`.
Open a trace with `playwright show-trace <path-to-trace.zip>`.

## Covered scenarios

- New user registration
- Logout and login with the registered user
- Opening a checking and a savings account, verified in the accounts overview

## Design notes

- Page Object Model keeps locators and page actions out of the tests.
- A `registered_user` fixture creates a fresh user for each test that needs one.
- The account type test is parametrized to cover both account types with one test function.
- The account form waits for the source account list to load before submitting,
  because the page throws a JavaScript error if the list is still empty.

## Known limitations

- Tests run against the public ParaBank demo, which is shared and can be unstable
  (for example, occasional HTTP 500 responses from the accounts service).
- Usernames are generated randomly per test to avoid collisions with other users.