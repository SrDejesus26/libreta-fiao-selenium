# Libreta de Fiao - Pruebas automatizadas con Selenium

Aplicación web (Flask) que simula la libreta de fiao de un colmado, con login y CRUD completo,
y su suite de pruebas automatizadas con Selenium + pytest (Python).

## Funciones de la app
- Login (usuario `admin`, clave `Admin123*`)
- Crear, listar/buscar, editar y eliminar fiaos (cliente, monto, descripción)
- Total fiado

## Instalación
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar la app
```
python app.py
```
Abrir http://127.0.0.1:5000

## Ejecutar las pruebas (con la app corriendo)
```
pytest -v --html=reports/reporte.html --self-contained-html
```
El reporte queda en `reports/reporte.html` y las capturas en `reports/screenshots/`.

## Historias de usuario
Documentadas en Jira (5 historias con criterios de aceptación y rechazo, 15 casos de prueba): https://wandel-de-jesus.atlassian.net/jira/software/projects/KAN/boards/1 

## Cobertura
| Historia | Camino feliz | Negativa | Límites |
|---|---|---|---|
| HU-1 Iniciar sesión | si | si | si |
| HU-2 Crear un fiao | si | si | si |
| HU-3 Buscar fiaos | si | si | si |
| HU-4 Editar un fiao | si | si | si |
| HU-5 Eliminar un fiao | si | si | si |

Autor: Wandel De Jesus - Matrícula 2025-2056