import uuid
from selenium.webdriver.common.by import By
from helpers import esperar, crear_fiao, nombre_unico, texto_pagina, xp


def test_hu2_crear_exitoso(sesion):                           # camino feliz
    nombre = nombre_unico()
    crear_fiao(sesion, nombre, "150.50", "Pan y leche")
    esperar(sesion, By.XPATH, xp(nombre))
    assert nombre in texto_pagina(sesion)


def test_hu2_crear_campos_vacios(sesion):                     # negativa
    crear_fiao(sesion, "", "", "")
    assert "obligatorio" in esperar(sesion, By.ID, "error-validacion").text.lower()


def test_hu2_crear_limites(sesion):                           # límites
    ok = ("A" * 36) + uuid.uuid4().hex[:4]                    # exactamente 40
    crear_fiao(sesion, ok, "100000", "limite maximo")
    esperar(sesion, By.XPATH, xp(ok))
    assert ok in texto_pagina(sesion)
    crear_fiao(sesion, "B" * 41, "10")                        # 41 -> rechazado
    assert "40" in esperar(sesion, By.ID, "error-validacion").text