<div align="center">

# 🧪 Python Pytest

**Unit testing practice with fixtures, parametrization and mocking**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-81_passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-99%25-brightgreen)

[Modules](#-whats-covered) • [Setup](#-getting-started) • [Run tests](#%EF%B8%8F-running-the-tests) • [Quiz answers](ANSWERS.md)

</div>

---

## 📖 About

A practice project (Assessment 7) on unit testing with [pytest](https://docs.pytest.org/). It contains five small Python modules, a test suite for each, and written answers to a pytest concept quiz.

---

## 📦 What’s covered

| Module | What it does | What the tests practise |
|---|---|---|
| [`bank_account.py`](src/bank_account.py) | Deposits, withdrawals, overdraft, transfers, interest, history | Fixtures, boundary values, exception matching |
| [`inventory.py`](src/inventory.py) | Stock levels with reserve, release and commit | Test-first development, chained fixtures, parametrization |
| [`net.py`](src/net.py) | URL fetch with retry and exponential backoff | `monkeypatch`, faking network calls and `sleep` |
| [`order_service.py`](src/order_service.py) | In-memory orders from draft to submitted | Test isolation and fixing unreliable tests |
| [`shipping.py`](src/shipping.py) | Shipping cost in INR, with express and free shipping | Table-driven tests with readable IDs |

---

## ✅ Test results

81 tests pass, with 99% line coverage of `src/`. The only lines not covered are the real network request in `net._get`, which the tests replace with a fake.

---

## 📸 Screenshots

![All 81 tests passing](screenshots/all-tests.png)

![Coverage report](screenshots/coverage.png)

<details>
<summary>BankAccount, 28 tests</summary>

![BankAccount, 28 tests](screenshots/bank-account.png)

</details>

<details>
<summary>OrderService, 11 tests</summary>

![OrderService, 11 tests](screenshots/order-service.png)

</details>

<details>
<summary>Shipping cost, 12 tests</summary>

![Shipping cost, 12 tests](screenshots/shipping.png)

</details>

<details>
<summary>Inventory, 24 tests</summary>

![Inventory, 24 tests](screenshots/inventory.png)

</details>

<details>
<summary>Fetch with retry, 6 tests</summary>

![Fetch with retry, 6 tests](screenshots/net.png)

</details>

<details>
<summary>Git history</summary>

![Git history](screenshots/git-history.png)

</details>

---

## 🗂️ Project structure

```
.
├── screenshots/    # Test run evidence
├── src/            # Application code
├── tests/          # One test file per module
├── ANSWERS.md      # Concept quiz answers
├── conftest.py     # Root conftest (currently empty)
├── pytest.ini      # Pytest configuration
└── requirements.txt
```

---

## 🚀 Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Gowthamone7/Python-Pytest.git
cd Python-Pytest

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶️ Running the tests

```bash
pytest                                          # all tests
pytest -v                                       # show each test name
pytest tests/test_inventory.py                  # one file
pytest -k overdraft                             # tests matching a keyword
pytest --cov=src --cov-report=term-missing      # coverage report
pytest -p no:randomly                           # keep the file order
pytest --count=100 -x                           # repeat to find flaky tests
```

`pytest-randomly` shuffles the test order on every run. To replay a particular order, pass the seed printed at the top of the output, for example `pytest -p randomly --randomly-seed=12345`.

---

## 💡 Testing practices used

- Each test gets a fresh object from a function-scoped fixture.
- Network calls and delays are replaced with fakes, so tests run quickly and offline.
- Invalid input is checked with `pytest.raises`, often with `match` to confirm the reason.
- `pythonpath = .` in `pytest.ini` lets tests import from `src`.

---

## 👤 Author

**Gowtham K C** ([@Gowthamone7](https://github.com/Gowthamone7))
