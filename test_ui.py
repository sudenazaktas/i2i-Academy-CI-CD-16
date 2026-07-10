"""Selenium UI test (Step C of the pipeline).

Runs Chrome in headless mode so it can execute inside a GitHub Actions
runner, which has no graphical display.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def test_python_org_homepage_loads():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    try:
        driver.get("https://www.python.org")
        assert "Welcome to Python.org" in driver.title
    finally:
        driver.quit()
