"""Proxy web FastAPI para servir la interfaz de diagnóstico adaptativo de SIGRA 2.0."""

import hmac
import json
import os
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse, Response
from pydantic import BaseModel, ConfigDict

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")
TIMEOUT_SEGUNDOS = int(os.getenv("SIGRA_PROXY_TIMEOUT", "30"))
HTML_PATH = Path(__file__).resolve().parent / "index.html"
APOYOS_JS_PATH = Path(__file__).resolve().parent / "apoyos_pedagogicos.js"
AUDIO_JS_PATH = Path(__file__).resolve().parent / "apoyo_auditivo.js"
SEGMENTACION_JS_PATH = Path(__file__).resolve().parent / "apoyo_segmentacion.js"
MODALIDADES_JS_PATH = Path(__file__).resolve().parent / "modalidades_respuesta.js"

app = FastAPI(title="SIGRA 2.0 Interfaz", version="2.0.0")

# --- Acceso del Panel Docente (control de nivel prototipo) ---
NOMBRE_COOKIE = "sigra_docente"
MAX_INTENTOS_FALLIDOS = 5  # intentos fallidos permitidos...
VENTANA_SEGUNDOS = 300  # ...dentro de esta ventana (5 minutos)

# Tokens de sesión docente válidos (solo viven en memoria: se pierden al reiniciar).
TOKENS_DOCENTE: set[str] = set()
# Momentos (time.time()) de los intentos fallidos recientes.
INTENTOS_FALLIDOS: list[float] = []


class EntradaDocente(BaseModel):
    """Cuerpo de /api/docente/entrar: solo acepta el campo `clave`."""

    model_config = ConfigDict(extra="forbid")
    clave: str


def _clave_configurada() -> str:
    """Lee la clave desde el entorno en cada uso (sin valor por defecto)."""
    return os.getenv("SIGRA_CLAVE_DOCENTE", "")


def _hay_sesion_docente(request: Request) -> bool:
    """Acceso libre por defecto cuando no hay SIGRA_CLAVE_DOCENTE configurada.

    Si el administrador define una clave en el entorno, exige cookie válida.
    """
    if not _clave_configurada():
        return True
    token = request.cookies.get(NOMBRE_COOKIE, "")
    return bool(token) and token in TOKENS_DOCENTE


def _respuesta_no_autorizado() -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content={"codigo": "no_autorizado", "mensaje": "Acceso docente requerido."},
    )


def _intentos_recientes() -> int:
    """Descarta intentos viejos y cuenta los que quedan dentro de la ventana."""
    limite = time.time() - VENTANA_SEGUNDOS
    INTENTOS_FALLIDOS[:] = [t for t in INTENTOS_FALLIDOS if t > limite]
    return len(INTENTOS_FALLIDOS)


@app.post("/api/docente/entrar")
def docente_entrar(datos: EntradaDocente):
    clave = _clave_configurada()
    if not clave:
        # Sin clave configurada, el Panel Docente está habilitado sin contraseña.
        return JSONResponse(content={"autenticado": True, "clave_configurada": False})
    if _intentos_recientes() >= MAX_INTENTOS_FALLIDOS:
        return JSONResponse(
            status_code=429,
            content={"codigo": "demasiados_intentos", "mensaje": "Demasiados intentos. Espera unos minutos."},
        )
    # compare_digest compara en tiempo constante (evita pistas por tiempo de respuesta).
    if not hmac.compare_digest(datos.clave.encode("utf-8"), clave.encode("utf-8")):
        INTENTOS_FALLIDOS.append(time.time())
        return JSONResponse(
            status_code=401,
            content={"codigo": "clave_incorrecta", "mensaje": "Clave incorrecta."},
        )
    INTENTOS_FALLIDOS.clear()
    token = secrets.token_urlsafe(32)
    TOKENS_DOCENTE.add(token)
    respuesta = JSONResponse(content={"autenticado": True})
    respuesta.set_cookie(NOMBRE_COOKIE, token, httponly=True, samesite="strict")
    return respuesta


@app.post("/api/docente/salir")
def docente_salir(request: Request):
    TOKENS_DOCENTE.discard(request.cookies.get(NOMBRE_COOKIE, ""))
    respuesta = JSONResponse(content={"autenticado": False})
    respuesta.delete_cookie(NOMBRE_COOKIE)
    return respuesta


@app.get("/api/docente/estado")
def docente_estado(request: Request):
    return {"autenticado": _hay_sesion_docente(request), "clave_configurada": bool(_clave_configurada())}


def _reenviar_json(ruta: str, metodo: str = "GET", cuerpo: bytes | None = None) -> tuple[int, dict | list]:
    """Envía una solicitud HTTP a la API interna y devuelve (status_code, json)."""
    url = f"{API_URL}{ruta}"
    cabeceras = {"Accept": "application/json"}
    if cuerpo is not None:
        cabeceras["Content-Type"] = "application/json"

    peticion = urllib.request.Request(url, data=cuerpo, headers=cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(peticion, timeout=TIMEOUT_SEGUNDOS) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        crudo = err.read().decode("utf-8", errors="replace")
        try:
            datos = json.loads(crudo)
        except json.JSONDecodeError:
            datos = {"codigo": "error_api", "mensaje": f"La API respondió HTTP {err.code}."}
        return err.code, datos
    except (urllib.error.URLError, TimeoutError):
        return 503, {
            "codigo": "api_no_disponible",
            "mensaje": "No fue posible conectar con la API de SIGRA 2.0. Verifica que esté en ejecución.",
        }


@app.get("/", response_class=HTMLResponse)
def inicio():
    """Entrega la página HTML principal de diagnóstico adaptativo."""
    return HTMLResponse(content=HTML_PATH.read_text(encoding="utf-8"))


@app.get("/apoyos_pedagogicos.js")
def script_apoyos_pedagogicos():
    """Entrega el módulo independiente de renderizado de apoyos pedagógicos."""
    return Response(
        content=APOYOS_JS_PATH.read_text(encoding="utf-8"),
        media_type="application/javascript; charset=utf-8",
    )


@app.get("/apoyo_auditivo.js")
def script_apoyo_auditivo():
    """Entrega el componente reutilizable de lectura auditiva inclusiva (Web Speech API)."""
    return Response(
        content=AUDIO_JS_PATH.read_text(encoding="utf-8"),
        media_type="application/javascript; charset=utf-8",
    )


@app.get("/apoyo_segmentacion.js")
def script_apoyo_segmentacion():
    """Entrega el componente reutilizable de segmentación de instrucciones."""
    return Response(
        content=SEGMENTACION_JS_PATH.read_text(encoding="utf-8"),
        media_type="application/javascript; charset=utf-8",
    )


@app.get("/modalidades_respuesta.js")
def script_modalidades_respuesta():
    """Entrega el componente reutilizable de modalidades alternativas de respuesta."""
    return Response(
        content=MODALIDADES_JS_PATH.read_text(encoding="utf-8"),
        media_type="application/javascript; charset=utf-8",
    )


@app.get("/salud")
def salud_interfaz():
    """Estado propio de la interfaz para Docker HEALTHCHECK."""
    return {"estado": "ok", "servicio": "sigra-interfaz", "api_url": API_URL}


@app.get("/api/salud")
def proxy_salud():
    codigo, datos = _reenviar_json("/salud", metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/mapa-curricular")
def proxy_mapa(curso: int | None = Query(default=None)):
    ruta = f"/mapa-curricular?curso={curso}" if curso is not None else "/mapa-curricular"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/mapa-curricular/grafo")
def proxy_mapa_grafo(request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    codigo, datos = _reenviar_json("/mapa-curricular/grafo", metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/matriz-q")
def proxy_matriz_q(
    request: Request,
    curso: int | None = Query(default=None),
    oa: str | None = Query(default=None),
):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    params = {}
    if curso is not None:
        params["curso"] = str(curso)
    if oa is not None and oa.strip():
        params["oa"] = oa.strip()
    ruta = f"/matriz-q?{urllib.parse.urlencode(params)}" if params else "/matriz-q"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/apoyos/{pregunta_id}")
def proxy_apoyo_pregunta(pregunta_id: str):
    ruta = f"/apoyos/{urllib.parse.quote(pregunta_id, safe='')}"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/apoyos/{pregunta_id}/auditivo")
def proxy_apoyo_auditivo_pregunta(pregunta_id: str):
    ruta = f"/apoyos/{urllib.parse.quote(pregunta_id, safe='')}/auditivo"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/apoyos/{pregunta_id}/segmentacion")
def proxy_apoyo_segmentacion_pregunta(pregunta_id: str):
    ruta = f"/apoyos/{urllib.parse.quote(pregunta_id, safe='')}/segmentacion"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/apoyos/{pregunta_id}/modalidades-respuesta")
def proxy_modalidades_respuesta_pregunta(pregunta_id: str):
    ruta = f"/apoyos/{urllib.parse.quote(pregunta_id, safe='')}/modalidades-respuesta"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/docente/banco-apoyos")
def proxy_docente_banco_apoyos(request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    codigo, datos = _reenviar_json("/docente/banco-apoyos", metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/iniciar")
async def proxy_iniciar(request: Request):
    cuerpo = await request.body()
    codigo, datos = _reenviar_json("/diagnosticos/iniciar", metodo="POST", cuerpo=cuerpo)
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/{sesion_id}/responder")
async def proxy_responder(sesion_id: str, request: Request):
    cuerpo = await request.body()
    codigo, datos = _reenviar_json(f"/diagnosticos/{sesion_id}/responder", metodo="POST", cuerpo=cuerpo)
    return JSONResponse(status_code=codigo, content=datos)


@app.get("/api/diagnosticos/{sesion_id}/resultado")
def proxy_resultado(sesion_id: str):
    codigo, datos = _reenviar_json(f"/diagnosticos/{sesion_id}/resultado", metodo="GET")
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/informe-grupal")
async def proxy_informe_grupal(request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    cuerpo = await request.body()
    codigo, datos = _reenviar_json("/diagnosticos/informe-grupal", metodo="POST", cuerpo=cuerpo)
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/plan-nivelacion")
async def proxy_plan_nivelacion(request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    # Reenvía el resumen pedagógico anónimo del curso al endpoint de plan de nivelación grupal.
    cuerpo = await request.body()
    codigo, datos = _reenviar_json(
        "/diagnosticos/plan-nivelacion",
        metodo="POST",
        cuerpo=cuerpo if cuerpo else b"{}",
    )
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/explicacion-local")
async def proxy_explicacion_local(request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    # Reenvía datos pedagógicos anónimos (curso, OA, habilidad, dificultad e imagen PNG) sin requerir sesión en RAM.
    cuerpo = await request.body()
    codigo, datos = _reenviar_json(
        "/diagnosticos/explicacion-local",
        metodo="POST",
        cuerpo=cuerpo if cuerpo else b"{}",
    )
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/{sesion_id}/explicacion")
async def proxy_explicacion(sesion_id: str, request: Request):
    if not _hay_sesion_docente(request):
        return _respuesta_no_autorizado()
    # Reenvía opcionalmente desarrollo_escrito e imagen_pizarra_base64 anónimos.
    cuerpo = await request.body()
    codigo, datos = _reenviar_json(
        f"/diagnosticos/{sesion_id}/explicacion",
        metodo="POST",
        cuerpo=cuerpo if cuerpo else b"{}",
    )
    return JSONResponse(status_code=codigo, content=datos)
