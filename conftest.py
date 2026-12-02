import os, base64, pytest, pytest_html
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from helpers import login, esperar

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000")
os.makedirs("reports/screenshots", exist_ok=True)


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    d.maximize_window()
    yield d
    d.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def sesion(driver, base_url):
    login(driver, base_url)
    esperar(driver, By.ID, "btn-nuevo")
    return driver


def pytest_html_report_title(report):
    report.title = "Reporte Selenium - Libreta de Fiao"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        driver = item.funcargs.get("driver")
        if driver:
            nombre = f"{item.name}_{datetime.now():%H%M%S}.png"
            ruta = os.path.join("reports", "screenshots", nombre)
            driver.save_screenshot(ruta)
            with open(ruta, "rb") as f:
                b64 = base64.b64encode(f.read()).decode()
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(b64))
            report.extras = extras