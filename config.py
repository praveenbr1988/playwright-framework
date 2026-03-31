# ============================================================
# config.py — Central configuration file
# ============================================================
# BEST PRACTICE: Never hardcode URLs or credentials inside
# your tests. Keep them here so changing them is easy and safe.
# In real projects, sensitive values (passwords) come from
# environment variables, not this file.
# ============================================================

import os

# --- App Under Test ---
BASE_URL = "https://practicetestautomation.com/practice-test-login/"

# --- Credentials ---
# We read from environment variables first, then fall back to defaults.
# Usage: export LOGIN_USERNAME=student  (in your terminal)
VALID_USERNAME = os.getenv("LOGIN_USERNAME", "student")
VALID_PASSWORD = os.getenv("LOGIN_PASSWORD", "Password123")

# --- Browser Settings ---
BROWSER = os.getenv("BROWSER", "chromium")   # chromium | firefox | webkit
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO = int(os.getenv("SLOW_MO", "0"))     # ms delay between actions (useful for demos)

# --- Timeouts (milliseconds) ---
DEFAULT_TIMEOUT = 10_000   # 10 seconds — how long Playwright waits for elements
