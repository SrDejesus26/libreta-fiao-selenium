import uuid
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def esperar(d, by, valor, t=10):
    return WebDriverWait(d, t).until(EC.visibility_of_element_located((by, valor)))


def nombre_unico(base="Don Pepe"):
    return f"{base} {uuid.uuid4().hex[:4]}"


def xp(nombre):
    return f"//tr[td[normalize-space()='{nombre}']]"


def texto_pagina(d):
    return d.find_element(By.TAG_NAME, "body").text


def login(d, base_url, usuario="admin", clave="Admin123*"):
    d.get(f"{base_url}/login")
    esperar(d, By.ID, "username").send_keys(usuario)
    d.find_element(By.ID, "password").send_keys(clave)
    d.find_element(By.ID, "btn-login").click()


def llenar_form(d, nombre, monto, desc=""):
    for id_, val in (("nombre", nombre), ("monto", monto), ("descripcion", desc)):
        c = esperar(d, By.ID, id_)
        c.clear()
        c.send_keys(val)
    d.find_element(By.ID, "btn-guardar").click()


def crear_fiao(d, nombre, monto="150.50", desc="Pan y leche"):
    esperar(d, By.ID, "btn-nuevo").click()
    llenar_form(d, nombre, monto, desc)


def buscar(d, texto):
    c = esperar(d, By.ID, "buscar")
    c.clear()
    c.send_keys(texto)
    d.find_element(By.ID, "btn-buscar").click()


def abrir_edicion(d, nombre):
    esperar(d, By.XPATH, xp(nombre)).find_element(By.LINK_TEXT, "Editar").click()


def eliminar(d, nombre):
    esperar(d, By.XPATH, xp(nombre)).find_element(By.XPATH, ".//button[text()='Eliminar']").click()


def alerta(d):
    return WebDriverWait(d, 10).until(EC.alert_is_present())


def desaparece(d, nombre):
    WebDriverWait(d, 10).until(EC.invisibility_of_element_located((By.XPATH, xp(nombre))))


def total(d):
    t = esperar(d, By.ID, "total").text
    return round(float(t.split("RD$")[1]), 2)