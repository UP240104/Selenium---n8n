import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

BASE_URL = os.getenv("N8N_BASE_URL", "http://localhost:5678")
VALID_EMAIL = os.getenv("N8N_VALID_EMAIL", "owner@example.com")
VALID_PASSWORD = os.getenv("N8N_VALID_PASSWORD", "ChangeMe123!")


@pytest.fixture(scope="function")
def driver():
    """Crea un navegador Chrome limpio para cada prueba y lo cierra al final."""
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless=new")  
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--disable-notifications")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(0)  

    yield drv

    drv.quit()


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def valid_credentials():
    return {"email": VALID_EMAIL, "password": VALID_PASSWORD}
