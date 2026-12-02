import math
from functools import wraps
from flask import Flask, request, redirect, session, url_for, render_template_string

app = Flask(__name__)
app.secret_key = "libreta-fiao"

USUARIO, CLAVE = "admin", "Admin123*"
fiaos = []
siguiente_id = 1

HEAD = '''<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Libreta de Fiao</title>
<style>body{font-family:Arial;max-width:760px;margin:30px auto}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #000;padding:6px}
.error{border:1px solid #000;padding:6px;margin:8px 0;font-weight:bold}</style></head>
<body><h1>Libreta de Fiao</h1>'''

LOGIN = '''<h2>Iniciar sesión</h2>
{% if error %}<div class="error" id="error">{{ error }}</div>{% endif %}
<form method="post">
<p>Usuario: <input id="username" name="username"></p>
<p>Contraseña: <input id="password" name="password" type="password"></p>
<button id="btn-login">Entrar</button></form></body></html>'''

LISTA = '''<p><a id="btn-nuevo" href="/nuevo">Nuevo fiao</a> | <a id="btn-salir" href="/logout">Salir</a></p>
<form method="get" action="/fiaos">
<input id="buscar" name="q" value="{{ q }}"><button id="btn-buscar">Buscar</button></form>
<p id="total">Total fiado: RD$ {{ "%.2f"|format(total) }}</p>
{% if datos %}
<table id="tabla"><tr><th>Cliente</th><th>Monto</th><th>Descripción</th><th>Acciones</th></tr>
{% for f in datos %}
<tr><td>{{ f.nombre }}</td><td>{{ "%.2f"|format(f.monto) }}</td><td>{{ f.descripcion }}</td>
<td><a id="editar-{{ f.id }}" href="/editar/{{ f.id }}">Editar</a>
<form method="post" action="/eliminar/{{ f.id }}" style="display:inline"
onsubmit="return confirm('¿Eliminar este fiao?')">
<button id="eliminar-{{ f.id }}">Eliminar</button></form></td></tr>
{% endfor %}</table>
{% else %}<p id="sin-resultados">Sin resultados</p>{% endif %}
</body></html>'''

FORM = '''<h2>{{ titulo }}</h2>
{% if error %}<div class="error" id="error-validacion">{{ error }}</div>{% endif %}
<form method="post">
<p>Cliente: <input id="nombre" name="nombre" value="{{ nombre }}"></p>
<p>Monto (RD$): <input id="monto" name="monto" value="{{ monto }}"></p>
<p>Descripción: <input id="descripcion" name="descripcion" value="{{ descripcion }}"></p>
<button id="btn-guardar">Guardar</button>
<a id="btn-cancelar" href="/fiaos">Cancelar</a></form></body></html>'''


def requiere_login(f):
    @wraps(f)
    def w(*a, **k):
        if not session.get("ok"):
            return redirect(url_for("login"))
        return f(*a, **k)
    return w


def validar(nombre, monto, desc):
    if not nombre.strip():
        return "El nombre es obligatorio"
    if len(nombre) > 40:
        return "El nombre no puede pasar de 40 caracteres"
    try:
        m = float(monto)
    except ValueError:
        return "El monto es obligatorio y debe ser un número"
    if not math.isfinite(m) or m <= 0 or m > 100000:
        return "El monto debe estar entre 0.01 y 100000"
    if len(desc) > 100:
        return "La descripción no puede pasar de 100 caracteres"
    return None


def buscar_fiao(fid):
    return next((x for x in fiaos if x["id"] == fid), None)


@app.route("/")
def inicio():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if request.form.get("username") == USUARIO and request.form.get("password") == CLAVE:
            session["ok"] = True
            return redirect(url_for("lista"))
        error = "Credenciales inválidas"
    return render_template_string(HEAD + LOGIN, error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/fiaos")
@requiere_login
def lista():
    q = request.args.get("q", "").strip().lower()
    datos = [f for f in fiaos if q in f["nombre"].lower()]
    total = sum(f["monto"] for f in fiaos)
    return render_template_string(HEAD + LISTA, datos=datos, q=q, total=total)


@app.route("/nuevo", methods=["GET", "POST"])
@requiere_login
def nuevo():
    global siguiente_id
    n = m = d = ""
    error = None
    if request.method == "POST":
        n, m, d = (request.form.get(k, "") for k in ("nombre", "monto", "descripcion"))
        error = validar(n, m, d)
        if not error:
            fiaos.append({"id": siguiente_id, "nombre": n.strip(),
                          "monto": float(m), "descripcion": d.strip()})
            siguiente_id += 1
            return redirect(url_for("lista"))
    return render_template_string(HEAD + FORM, titulo="Nuevo fiao", error=error,
                                  nombre=n, monto=m, descripcion=d)


@app.route("/editar/<int:fid>", methods=["GET", "POST"])
@requiere_login
def editar(fid):
    f = buscar_fiao(fid)
    if not f:
        return redirect(url_for("lista"))
    n, m, d = f["nombre"], f["monto"], f["descripcion"]
    error = None
    if request.method == "POST":
        n, m, d = (request.form.get(k, "") for k in ("nombre", "monto", "descripcion"))
        error = validar(n, m, d)
        if not error:
            f.update(nombre=n.strip(), monto=float(m), descripcion=d.strip())
            return redirect(url_for("lista"))
    return render_template_string(HEAD + FORM, titulo="Editar fiao", error=error,
                                  nombre=n, monto=m, descripcion=d)


@app.route("/eliminar/<int:fid>", methods=["POST"])
@requiere_login
def eliminar(fid):
    global fiaos
    fiaos = [x for x in fiaos if x["id"] != fid]
    return redirect(url_for("lista"))


if __name__ == "__main__":
    app.run(port=5000)