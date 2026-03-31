# Playwright Login Test Framework (Python)

A beginner-friendly, industry-standard Playwright test framework using Python.  
Tests run against: https://practicetestautomation.com/practice-test-login/

---

## Project Structure

```
playwright_framework/
│
├── config.py                  # Central config: URLs, credentials, browser settings
├── conftest.py                # Pytest fixtures: browser, page, login_page
├── pytest.ini                 # Pytest settings and custom markers
├── requirements.txt           # Python dependencies
│
├── pages/
│   ├── __init__.py
│   └── login_page.py          # Page Object Model for the login page
│
└── tests/
    ├── __init__.py
    └── test_login.py          # All login test cases
```

---

## Step-by-Step Setup

### Step 1 — Prerequisites
Make sure you have Python 3.8+ installed:
```bash
python --version
```

### Step 2 — Create a virtual environment
A virtual environment keeps your project's packages isolated:
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Install Playwright browsers
Playwright downloads its own browser binaries (Chromium, Firefox, WebKit):
```bash
playwright install
```

### Step 5 — Run all tests
```bash
pytest
```

### Step 6 — Run with the browser visible (headed mode)
Great for debugging — you'll see the browser open and click around:
```bash
HEADLESS=false pytest
```

### Step 7 — Run a single test
```bash
pytest tests/test_login.py::TestLogin::test_successful_login
```

### Step 8 — Slow down execution (demo mode)
```bash
HEADLESS=false SLOW_MO=1000 pytest   # 1 second between each action
```

---

## Key Concepts You've Learned

| Concept | File | Why It Matters |
|---|---|---|
| **Page Object Model** | `pages/login_page.py` | Keeps test code clean; one place to update selectors |
| **Fixtures** | `conftest.py` | Reusable setup/teardown; no copy-paste |
| **Config file** | `config.py` | No hardcoded values in tests |
| **AAA pattern** | `tests/test_login.py` | Arrange / Act / Assert — readable test structure |
| **Parametrize** | `tests/test_login.py` | Run one test with many inputs |
| **pytest.ini** | `pytest.ini` | Central test runner config |

---

## Next Steps

- Add more Page Objects (e.g. `pages/dashboard_page.py`)
- Add screenshot on failure using a pytest fixture
- Add HTML report: `pip install pytest-html` then `pytest --html=report.html`
- Set up GitHub Actions for CI/CD
- Use `.env` files for secrets (python-dotenv)
