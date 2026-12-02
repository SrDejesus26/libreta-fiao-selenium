from selenium.webdriver.common.by import By
from helpers import (esperar, crear_fiao, eliminar, alerta, desaparece,
                     nombre_unico, texto_pagina, total, xp)


def test_hu5_eliminar_confirmando(sesion):                    # camino feliz
    nombre = nombre_unico("Borrar")
    crear_fiao(sesion, nombre)
    eliminar(sesion, nombre)
    alerta(sesion).accept()
    desaparece(sesion, nombre)
    assert nombre not in texto_pagina(sesion)


def test_hu5_eliminar_cancelado(sesion):                      # negativa
    nombre = nombre_unico("Borrar")
    crear_fiao(sesion, nombre)
    eliminar(sesion, nombre)
    alerta(sesion).dismiss()
    assert esperar(sesion, By.XPATH, xp(nombre)).is_displayed()


def test_hu5_eliminar_limite_total(sesion):                   # límites
    nombre = nombre_unico("Borrar")
    antes = total(sesion)
    crear_fiao(sesion, nombre, "100000")
    assert total(sesion) == round(antes + 100000, 2)
    eliminar(sesion, nombre)
    alerta(sesion).accept()
    desaparece(sesion, nombre)
    assert total(sesion) == antes