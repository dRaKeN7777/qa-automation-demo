# QA Automation Demo — Playwright (Python)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Stars](https://img.shields.io/github/stars/dRaKeN7777/qa-automation-demo?style=social)](https://github.com/dRaKeN7777/qa-automation-demo)

A small, real browser-testing project that demonstrates the core QA loop: write test
cases, automate the important user journeys, and document everything clearly.

Built with **Playwright** (Python) + **pytest**. Tests a public demo e-commerce app
([Swag Labs](https://www.saucedemo.com)) and a public REST test API
([ReqRes](https://reqres.in)).

## Why this project

I built this to turn my Python foundation into practical QA automation — covering the
three things a QA engineer does every day:

1. **Manual test planning** — see [`TEST_CASES.md`](TEST_CASES.md) for the login-page
   test plan I would run by hand.
2. **Automated UI tests** — `tests/test_login.py` and `tests/test_checkout.py`.
3. **API testing** — `tests/test_api.py`.

## Running the tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Run a single file:

```bash
pytest tests/test_login.py -v
```

## What's covered

| File | What it tests |
|------|---------------|
| `tests/test_login.py` | Valid login, wrong password, locked-out user, empty credentials, sorting |
| `tests/test_checkout.py` | Full add-to-cart → checkout → complete order journey |
| `tests/test_api.py` | REST API GET/response-shape assertions |

## Tech

- Python 3
- Playwright (Chromium)
- pytest
