Python Pytest

A practice project (Assessment 7) on unit testing with pytest. It contains five small Python modules, a test suite for each, and written answers to a pytest concept quiz.

What’s covered

Module 	What it does 	What the tests practise
bank_account.py 	Deposits, withdrawals, overdraft, transfers, interest, history 	Fixtures, boundary values, exception matching
inventory.py 	Stock levels with reserve, release and commit 	Test-first development, chained fixtures, parametrization
net.py 	URL fetch with retry and exponential backoff 	monkeypatch, faking network calls and sleep
order_service.py 	In-memory orders from draft to submitted 	Test isolation and fixing unreliable tests
shipping.py 	Shipping cost in INR, with express and free shipping 	Table-driven tests with readable IDs

Test results

81 tests pass, with 99% line coverage of src/. The only lines not covered are the real network request in net._get, which the tests replace with a fake.

Project structure

.
├── src/            # Application code
├── tests/          # One test file per module
├── ANSWERS.md      # Concept quiz answers
├── conftest.py     # Root conftest (currently empty)
├── pytest.ini      # Pytest configuration
└── requirements.txt

Getting started

Requires Python 3.10 or newer.

git clone https://github.com/Gowthamone7/Python-Pytest.git
cd Python-Pytest

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install -r requirements.txt

Running the tests

pytest                                          # all tests
pytest -v                                       # show each test name
pytest tests/test_inventory.py                  # one file
pytest -k overdraft                             # tests matching a keyword
pytest --cov=src --cov-report=term-missing      # coverage report
pytest -p no:randomly                           # keep the file order
pytest --count=100 -x                           # repeat to find flaky tests

pytest-randomly shuffles the test order on every run. To replay a particular order, pass the seed printed at the top of the output, for example pytest -p randomly --randomly-seed=12345.

Testing practices used

• Each test gets a fresh object from a function-scoped fixture.
• Network calls and delays are replaced with fakes, so tests run quickly and offline.
• Invalid input is checked with pytest.raises, often with match to confirm the reason.
• pythonpath = . in pytest.ini lets tests import from src.
