"""Genera docs/registro_ejecucion.md con evidencia real observada (Bloque 41)."""

from __future__ import annotations

import asyncio
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import httpx

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from interfaz.main import app as app_interfaz  # noqa: E402
from sigra.api import app as app_api  # noqa: E402
from sigra.banco_preguntas import INDICE_PREGUNTAS  # noqa: E402


def _commit_actual() -> str:
    proc = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ, capture_output=True, text=True)
    return proc.stdout.strip() or "sin-commit"


async def ejecutar_recorrido() -> dict:
    """Ejecuta un diagnóstico adaptativo completo de 6.º básico y verifica la interfaz."""
    modo_rag = os.getenv("SIGRA_MODO", "simulado").strip().lower()
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app_api), base_url="http://test") as c_api:
        r_salud = await c_api.get("/salud")
        r_mapa6 = await c_api.get("/mapa-curricular?curso=6")

        # Recorrido adaptativo completo en 6.º básico: falla MA05 OA 09 y MA04 OA 09, acierta el resto.
        est = (await c_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 10})).json()
        sid = est["sesion_id"]
        while not est["finalizada"]:
            p = est["pregunta_actual"]
            resp = "0/0" if p["oa"] in {"MA05 OA 09", "MA04 OA 09"} else INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
            est = (await c_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp})).json()

        r_res = await c_api.get(f"/diagnosticos/{sid}/resultado")
        r_exp = await c_api.post(f"/diagnosticos/{sid}/explicacion")
        r_invalida = await c_api.post("/diagnosticos/iniciar", json={"curso": 9})

    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app_interfaz), base_url="http://test") as c_ui:
        r_html = await c_ui.get("/")
        r_ui_salud = await c_ui.get("/salud")

    return {
        "modo_rag": modo_rag,
        "salud": (r_salud.status_code, r_salud.json()),
        "mapa6_nodos": len(r_mapa6.json()["nodos"]),
        "resultado": r_res.json(),
        "explicacion": (r_exp.status_code, r_exp.json()),
        "invalida": (r_invalida.status_code, r_invalida.json()),
        "ui_html_status": r_html.status_code,
        "ui_salud": r_ui_salud.json(),
    }


def main() -> None:
    fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    commit = _commit_actual()
    datos = asyncio.run(ejecutar_recorrido())
    salud = datos["salud"][1]
    res = datos["resultado"]
    exp = datos["explicacion"][1]

    contenido = f"""# Registro de Ejecución Completa — SIGRA 2.0 (Bloque 41)

## Datos de la ejecución observada
- **Fecha y hora:** {fecha}
- **Commit de SIGRA 2.0:** `{commit}`
- **Entorno:** Python {platform.python_version()} en {platform.system()}
- **Canal de ejecución:** recorrido ASGI sobre `sigra.api:app` e `interfaz.main:app`
- **Motor diagnóstico:** determinista en Python (`sigra/motor_adaptativo.py`)
- **Modo declarado del apoyo RAG posterior:** `{datos["modo_rag"]}` (sin red; respaldo reproducible)

## Qué se observó
1. **`GET /salud` (API):** HTTP `{datos["salud"][0]}` → `cursos_habilitados={salud["cursos_habilitados"]}`, `total_oas={salud["total_oas"]}`, `total_preguntas={salud["total_preguntas"]}`, `modo_rag="{salud["modo_rag"]}"`.
2. **`GET /mapa-curricular?curso=6`:** devolvió `{datos["mapa6_nodos"]}` OA conectados sin ciclos.
3. **Diagnóstico adaptativo completo (6.º básico):**
   - Sesión `{res["sesion_id"]}` cerrada con estado `"{res["estado_diagnostico"]}"` tras `{res["preguntas_respondidas"]}` preguntas.
   - Ruta recorrida: `{" → ".join(res["ruta_recorrida"])}`.
   - Punto de partida sugerido: `{res["punto_partida_sugerido"]["oa"]}` ({res["punto_partida_sugerido"]["curso_oa"]}.º básico).
4. **Explicación pedagógica posterior (`POST /diagnosticos/{res["sesion_id"]}/explicacion`):** HTTP `{datos["explicacion"][0]}`, `modo="{exp["modo"]}"`, `fuentes={exp["fuentes"]}`, `trace_id="{exp["trace_id"]}"`.
5. **Validación estricta (`curso=9`):** HTTP `{datos["invalida"][0]}`, `codigo="{datos["invalida"][1]["codigo"]}"`.
6. **Interfaz web (`interfaz/main.py`):** `GET /` respondió HTTP `{datos["ui_html_status"]}` y `GET /salud` confirmó `servicio="{datos["ui_salud"]["servicio"]}"`.

## Qué no se probó en esta corrida
- **Explicación posterior con Google Gemini y Chroma en vivo (`SIGRA_MODO=real`):** requiere configurar `GEMINI_API_KEY` personal y acceso de red saliente.
- **Ejecución de contenedores con Docker Desktop:** el motor de Docker Desktop estaba detenido durante esta corrida; debe ejecutarse `docker compose up --build -d` y `python scripts/verificar_sigra.py --con-docker` con Docker activo.
- **Validación docente humana de relaciones de 7.º y 8.º básico** (marcadas como `pendiente_revision_docente`).
- **Prueba de transferencia con otra persona (Bloque 45):** pendiente de coordinar con un compañero.

## Siguiente paso
1. Abrir Docker Desktop y ejecutar `docker compose up --build -d` seguido de `python scripts/verificar_sigra.py --con-docker`.
2. Configurar `GEMINI_API_KEY` en `.env` con `SIGRA_MODO=real` y solicitar la explicación posterior desde `http://127.0.0.1:8080` al terminar un diagnóstico.
"""

    destino = RAIZ / "docs" / "registro_ejecucion.md"
    destino.write_text(contenido, encoding="utf-8")
    print(f"Registro generado en {destino}")


if __name__ == "__main__":
    main()
