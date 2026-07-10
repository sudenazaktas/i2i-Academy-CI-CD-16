# i2i-Academy-CI-CD-16

A minimal continuous testing and deployment pipeline built with **GitHub Actions**.

## What it does

On every push to the repository, the workflow in `.github/workflows/ci-cd.yml`:

1. **Sets up Python** on an Ubuntu runner and installs the dependencies (`pytest`, `selenium`).
2. **Runs a unit test** (`test_unit.py`) that validates a telecom tax calculation function with pytest.
3. **Runs a Selenium UI test** (`test_ui.py`) that launches a headless Chrome browser, navigates to python.org and verifies the page title.
4. **Simulates a deployment** — if and only if both tests pass, it prints:
   `All tests passed! Application successfully deployed to production.`

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Telecom tax calculation function under test |
| `test_unit.py` | Unit test (pytest) |
| `test_ui.py` | Headless Selenium UI test |
| `requirements.txt` | Python dependencies |
| `.github/workflows/ci-cd.yml` | CI/CD pipeline definition |

## Running locally

```bash
pip install -r requirements.txt
pytest test_unit.py -v   # unit test
pytest test_ui.py -v     # UI test (requires Chrome)
```
