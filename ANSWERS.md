# Assessment 7 – Python Pytest

## Concept Quiz Answers

### 1. Module-scoped mutable fixture

If I change the order of the tests, one of them might fail even though I haven't changed the test code. This happens because a module-scoped fixture shares the same object between tests, so changes made by one test can affect another.

### 2. Fixture resolution in conftest.py

The test will use the `client` fixture from `tests/unit/conftest.py` because it is closer to the test file. Pytest gives priority to the fixture available in the nearest scope.

### 3. Parameterization versus loops

I would prefer `@pytest.mark.parametrize` when testing the same functionality with different inputs. It shows a separate result for each input, making it easier to identify which case failed, whereas a normal loop usually stops at the first failed assertion.

### 4. Incorrect exception testing

The test might pass because some other statement raises a `ValueError` or because the exception is raised for the wrong reason. Using the `match` argument helps verify the exception message, and keeping only the required function call inside `pytest.raises()` avoids unrelated exceptions.

### 5. Test failure versus test error

A failure means the test ran but an assertion failed or an unexpected exception occurred in the test body. An error usually happens during collection, setup or teardown, and a fixture setup error indicates that something went wrong before the test could execute.

### 6. Patching the correct dependency

I would patch `src.net._get` because I am testing the retry functionality, not the actual network connection. If the developer later replaces `urllib` with another HTTP library or imports `urlopen` directly, patching `urllib.request.urlopen` may stop working.

### 7. monkeypatch versus unittest.mock.patch

I find `monkeypatch` useful for temporarily changing functions, environment variables and paths during testing. `unittest.mock.patch` is more useful when I need features such as `autospec`, tracking function calls or controlling return values using mock objects.

### 8. ModuleNotFoundError in CI

One possible reason is that the project root is missing from Python's import path, which can be fixed by adding `pythonpath = .` in `pytest.ini`. Another possibility is that pytest's default import mode causes a naming conflict, in which case `--import-mode=importlib` can help, provided the source package is already importable.

### 9. Understanding line coverage

Getting 100% line coverage means that every executable statement included in the coverage report has been executed during testing. However, it does not mean that the tests can detect every bug, so mutation testing is useful for checking how effective our assertions actually are.

### 10. Investigating a flaky test

First, I would use `pytest-repeat` with `--count=100 -x -vv` to reproduce the failure. Then I would use `pytest-randomly` with different seeds and compare the results with `-p no:randomly` to check for order dependency. I would also run the failing test separately and use `--setup-show`, `--pdb` or debug logs to investigate the actual cause.