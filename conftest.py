import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


load_dotenv()


class _SecretString(str):
    def __repr__(self) -> str:
        return "'<configured-user-id>'"


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://qae-assignment-tau.vercel.app")


@pytest.fixture(scope="session")
def api_base_url() -> str:
    return os.getenv("API_BASE_URL", "https://qae-assignment-tau.vercel.app/api")


@pytest.fixture(scope="session")
def user_id() -> str:
    value = os.getenv("USER_ID")
    if not value or value == "replace-with-your-user-id":
        pytest.fail("Set USER_ID in .env before running tests.")
    return _SecretString(value)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-logging")
    options.add_argument("--log-level=3")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    if os.getenv("HEADLESS", "true").lower() != "false":
        options.add_argument("--headless=new")

    service = Service(log_output=os.devnull)
    browser = webdriver.Chrome(options=options, service=service)
    yield browser
    browser.quit()
