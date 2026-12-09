"""Proxy web FastAPI para servir la interfaz de diagnóstico adaptativo de SIGRA 2.0."""

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")
TIMEOUT_SEGUNDOS = int(os.getenv("SIGRA_PROXY_TIMEOUT", "30"))
HTML_PATH = Path(__file__).resolve().parent / "index.html"

app = FastAPI(title="SIGRA 2.0 Interfaz", version="2.0.0")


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


@app.get("/api/matriz-q")
def proxy_matriz_q(
    curso: int | None = Query(default=None),
    oa: str | None = Query(default=None),
):
    params = {}
    if curso is not None:
        params["curso"] = str(curso)
    if oa is not None and oa.strip():
        params["oa"] = oa.strip()
    ruta = f"/matriz-q?{urllib.parse.urlencode(params)}" if params else "/matriz-q"
    codigo, datos = _reenviar_json(ruta, metodo="GET")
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
    cuerpo = await request.body()
    codigo, datos = _reenviar_json("/diagnosticos/informe-grupal", metodo="POST", cuerpo=cuerpo)
    return JSONResponse(status_code=codigo, content=datos)


@app.post("/api/diagnosticos/{sesion_id}/explicacion")
async def proxy_explicacion(sesion_id: str, request: Request):
    # Reenvía opcionalmente desarrollo_escrito e imagen_pizarra_base64 anónimos.
    cuerpo = await request.body()
    codigo, datos = _reenviar_json(
        f"/diagnosticos/{sesion_id}/explicacion",
        metodo="POST",
        cuerpo=cuerpo if cuerpo else b"{}",
    )
    return JSONResponse(status_code=codigo, content=datos)
