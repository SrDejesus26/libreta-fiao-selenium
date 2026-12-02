from selenium.webdriver.common.by import By
from helpers import login, esperar


def test_hu1_login_exitoso(driver, base_url):                 # camino feliz
    login(driver, base_url)
    esperar(driver, By.ID, "btn-nuevo")
    assert "/fiaos" in driver.current_url


def test_hu1_login_clave_incorrecta(driver, base_url):        # negativa
    login(driver, base_url, "admin", "clave-mala")
    assert "inválid" in esperar(driver, By.ID, "error").text.lower()
    assert "/fiaos" not in driver.current_url


def test_hu1_login_limites(driver, base_url):                 # límites
    login(driver, base_url, "u" * 300, "p" * 300)
    assert "inválid" in esperar(driver, By.ID, "error").text.lower()
    login(driver, base_url, "", "")
    assert "inválid" in esperar(driver, By.ID, "error").text.lower()