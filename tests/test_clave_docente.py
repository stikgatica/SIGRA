"""Pruebas del acceso al Panel Docente (clave validada en el servidor)."""

import pytest

import interfaz.main as principal

CLAVE_PRUEBA = "clave-solo-para-pruebas"  # valor falso, existe solo dentro de los tests
RUTAS_DOCENTE = (
    ("POST", "/api/diagnosticos/informe-grupal"),
    ("POST", "/api/diagnosticos/abc/explicacion"),
    ("GET", "/api/matriz-q"),
)


@pytest.fixture(autouse=True)
def estado_limpio(monkeypatch):
    """Cada prueba parte sin sesiones ni intentos fallidos, y sin proxy real a la API."""
    principal.TOKENS_DOCENTE.clear()
    principal.INTENTOS_FALLIDOS.clear()
    monkeypatch.setattr(principal, "_reenviar_json", lambda *a, **k: (200, {"ok": True}))
    yield
    principal.TOKENS_DOCENTE.clear()
    principal.INTENTOS_FALLIDOS.clear()


def _entrar(cliente, clave):
    return cliente.post("/api/docente/entrar", json={"clave": clave})


def test_sin_clave_configurada_el_panel_abre_sin_contrasena(cliente_interfaz, monkeypatch):
    monkeypatch.delenv("SIGRA_CLAVE_DOCENTE", raising=False)
    estado = cliente_interfaz.get("/api/docente/estado")
    assert estado.status_code == 200
    assert estado.json() == {"autenticado": True, "clave_configurada": False}
    for metodo, ruta in RUTAS_DOCENTE:
        resp = cliente_interfaz.request(metodo, ruta, json={} if metodo == "POST" else None)
        assert resp.status_code == 200, ruta
    r = _entrar(cliente_interfaz, "")
    assert r.status_code == 200
    assert r.json()["autenticado"] is True


def test_clave_incorrecta_da_401_sin_cookie(cliente_interfaz, monkeypatch):
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", CLAVE_PRUEBA)
    r = _entrar(cliente_interfaz, "otra")
    assert r.status_code == 401
    assert "sigra_docente" not in r.cookies


def test_clave_correcta_entrega_cookie_y_abre_los_proxies(cliente_interfaz, monkeypatch):
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", CLAVE_PRUEBA)
    r = _entrar(cliente_interfaz, CLAVE_PRUEBA)
    assert r.status_code == 200
    cookie = r.cookies.get("sigra_docente")
    assert cookie
    set_cookie = r.headers["set-cookie"].lower()
    assert "httponly" in set_cookie and "samesite=strict" in set_cookie

    for metodo, ruta in RUTAS_DOCENTE:
        resp = cliente_interfaz.request(metodo, ruta, cookies={"sigra_docente": cookie}, json={} if metodo == "POST" else None)
        assert resp.status_code == 200, ruta

    estado = cliente_interfaz.get("/api/docente/estado", cookies={"sigra_docente": cookie})
    assert estado.json()["autenticado"] is True

    # Al salir, el token deja de valer.
    cliente_interfaz.post("/api/docente/salir", cookies={"sigra_docente": cookie})
    resp = cliente_interfaz.get("/api/matriz-q", cookies={"sigra_docente": cookie})
    assert resp.status_code == 401


def test_con_clave_configurada_sin_cookie_los_proxies_docentes_dan_401(cliente_interfaz, monkeypatch):
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", CLAVE_PRUEBA)
    for metodo, ruta in RUTAS_DOCENTE:
        resp = cliente_interfaz.request(metodo, ruta, json={} if metodo == "POST" else None)
        assert resp.status_code == 401, ruta
    assert cliente_interfaz.get("/api/docente/estado").json() == {
        "autenticado": False,
        "clave_configurada": True,
    }


def test_rutas_del_estudiante_no_piden_clave(cliente_interfaz):
    assert cliente_interfaz.post("/api/diagnosticos/iniciar", json={}).status_code == 200
    assert cliente_interfaz.post("/api/diagnosticos/abc/responder", json={}).status_code == 200
    assert cliente_interfaz.get("/api/diagnosticos/abc/resultado").status_code == 200


def test_bloqueo_tras_cinco_intentos_fallidos(cliente_interfaz, monkeypatch):
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", CLAVE_PRUEBA)
    for _ in range(5):
        assert _entrar(cliente_interfaz, "mala").status_code == 401
    # Incluso con la clave correcta, ahora queda bloqueado temporalmente.
    assert _entrar(cliente_interfaz, CLAVE_PRUEBA).status_code == 429


def test_cuerpo_con_campos_extra_se_rechaza(cliente_interfaz, monkeypatch):
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", CLAVE_PRUEBA)
    r = cliente_interfaz.post("/api/docente/entrar", json={"clave": "x", "otro": 1})
    assert r.status_code == 422


def test_html_oculta_encabezado_tecnico_al_estudiante(cliente_interfaz):
    html = cliente_interfaz.get("/").text
    assert "panel-clave-docente" in html and 'id="clave-docente"' in html
    # El badge técnico vive dentro de la vista docente, no en el encabezado.
    assert html.index('id="vista-docente"') < html.index('id="estado-api"')
    assert "Avisa a tu profesor" in html
    assert "localStorage" not in html.split('id="btn-entrar-docente"')[1].split("</script>")[0]
