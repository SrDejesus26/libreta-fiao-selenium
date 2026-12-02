from selenium.webdriver.common.by import By
from helpers import (esperar, crear_fiao, abrir_edicion, llenar_form,
                     nombre_unico, xp)


def test_hu4_editar_exitoso(sesion):                          # camino feliz
    nombre = nombre_unico("Edit")
    crear_fiao(sesion, nombre, "100")
    abrir_edicion(sesion, nombre)
    llenar_form(sesion, nombre, "200", "Actualizado")
    fila = esperar(sesion, By.XPATH, xp(nombre))
    assert "200.00" in fila.text and "Actualizado" in fila.text


def test_hu4_editar_nombre_vacio(sesion):                     # negativa
    nombre = nombre_unico("Edit")
    crear_fiao(sesion, nombre, "100")
    abrir_edicion(sesion, nombre)
    llenar_form(sesion, "", "100")
    assert "obligatorio" in esperar(sesion, By.ID, "error-validacion").text.lower()


def test_hu4_editar_limites_monto(sesion):                    # límites
    nombre = nombre_unico("Edit")
    crear_fiao(sesion, nombre, "50")
    abrir_edicion(sesion, nombre)
    llenar_form(sesion, nombre, "0.01")                       # mínimo válido
    assert "0.01" in esperar(sesion, By.XPATH, xp(nombre)).text
    abrir_edicion(sesion, nombre)
    llenar_form(sesion, nombre, "100000.01")                  # sobre el máximo
    assert "100000" in esperar(sesion, By.ID, "error-validacion").text