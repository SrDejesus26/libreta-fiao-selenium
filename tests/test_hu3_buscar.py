from selenium.webdriver.common.by import By
from helpers import esperar, crear_fiao, buscar, nombre_unico, texto_pagina, xp


def test_hu3_buscar_existente(sesion):                        # camino feliz
    nombre = nombre_unico("Dona Rosa")
    crear_fiao(sesion, nombre)
    buscar(sesion, nombre)
    esperar(sesion, By.XPATH, xp(nombre))
    assert nombre in texto_pagina(sesion)


def test_hu3_buscar_inexistente(sesion):                      # negativa
    buscar(sesion, "zzz-no-existe-999")
    assert "sin resultados" in esperar(sesion, By.ID, "sin-resultados").text.lower()


def test_hu3_buscar_limites(sesion):                          # límites
    buscar(sesion, "a")
    esperar(sesion, By.ID, "buscar")
    assert "Internal Server Error" not in texto_pagina(sesion)
    buscar(sesion, "x" * 200)
    assert "sin resultados" in esperar(sesion, By.ID, "sin-resultados").text.lower()