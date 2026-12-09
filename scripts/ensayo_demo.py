"""Ensayo cronometrado de los 5 pasos de demostración de SIGRA 2.0 y respaldo."""

from __future__ import annotations

import asyncio
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from sigra.api import app as app_api  # noqa: E402
from sigra.banco_preguntas import INDICE_PREGUNTAS  # noqa: E402


def _commit_actual() -> str:
    proc = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ, capture_output=True, text=True)
    return proc.stdout.strip() or "sin-commit"


async def ejecutar_pasos_demo() -> tuple[list[dict], float]:
    """Ejecuta los 5 pasos cronometrados de la demo de diagnóstico adaptativo SIGRA 2.0."""
    inicio_total = time.perf_counter()
    pasos: list[dict] = []

    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app_api), base_url="http://test") as c:
        # Paso 1: Salud y cobertura 1.º a 8.º básico
        t0 = time.perf_counter()
        r1 = await c.get("/salud")
        d1 = r1.json()
        pasos.append({
            "paso": "1. Salud y cobertura curricular 1.º-8.º (GET /salud)",
            "status": r1.status_code,
            "resumen": f"cursos={d1['cursos_habilitados']}, total_oas={d1['total_oas']}, total_preguntas={d1['total_preguntas']}",
            "ms": int((time.perf_counter() - t0) * 1000),
        })

        # Paso 2: Mapa curricular de 6.º básico sin ciclos
        t0 = time.perf_counter()
        r2 = await c.get("/mapa-curricular?curso=6")
        d2 = r2.json()
        pasos.append({
            "paso": "2. Mapa curricular de 6.º básico (GET /mapa-curricular?curso=6)",
            "status": r2.status_code,
            "resumen": f"oas_entrada={d2['oas_entrada']}, grafo_sin_ciclos={d2['grafo_sin_ciclos']}, nodos={len(d2['nodos'])}",
            "ms": int((time.perf_counter() - t0) * 1000),
        })

        # Paso 3: Recorrido adaptativo real en 6.º básico con descenso a prerrequisitos
        t0 = time.perf_counter()
        est = (await c.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 10})).json()
        sid = est["sesion_id"]
        oa_con_error = est["pregunta_actual"]["oa"]
        while not est["finalizada"]:
            p = est["pregunta_actual"]
            resp = "respuesta_erronea_demo" if p["oa"] == oa_con_error else INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
            est = (await c.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp})).json()
        res = est["resultado"]
        punto_partida = res["punto_partida_sugerido"]["oa"] if res.get("punto_partida_sugerido") else "sin_brechas"
        pasos.append({
            "paso": "3. Diagnóstico adaptativo 6.º básico (iniciar + responder + resultado)",
            "status": 200,
            "resumen": f"ruta={' -> '.join(res['ruta_recorrida'])} | punto_partida={punto_partida}",
            "ms": int((time.perf_counter() - t0) * 1000),
        })

        # Paso 4: Explicación pedagógica posterior con RAG y fuentes
        t0 = time.perf_counter()
        r4 = await c.post(f"/diagnosticos/{sid}/explicacion")
        d4 = r4.json()
        pasos.append({
            "paso": "4. Explicación posterior con RAG y fuentes (POST /diagnosticos/{id}/explicacion)",
            "status": r4.status_code,
            "resumen": f"modo={d4['modo']} | fuentes={d4['fuentes']} | trace_id={d4['trace_id']}",
            "ms": int((time.perf_counter() - t0) * 1000),
        })

        # Paso 5: Validación estricta (rechaza datos personales extra y curso fuera de rango)
        t0 = time.perf_counter()
        r5a = await c.post("/diagnosticos/iniciar", json={"curso": 9})
        r5b = await c.post("/diagnosticos/iniciar", json={"curso": 6, "nombre": "Juan"})
        pasos.append({
            "paso": "5. Validación estricta y privacidad (HTTP 422)",
            "status": f"{r5a.status_code} / {r5b.status_code}",
            "resumen": f"curso_9={r5a.json()['codigo']} | campo_extra={r5b.json()['codigo']}",
            "ms": int((time.perf_counter() - t0) * 1000),
        })

    total_seg = round(time.perf_counter() - inicio_total, 3)
    return pasos, total_seg


def main() -> None:
    fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    commit = _commit_actual()
    pasos, total_seg = asyncio.run(ejecutar_pasos_demo())

    lineas = [
        "# Respaldo de Demostración — SIGRA 2.0 (Gate 3)",
        "",
        f"- **Fecha de ensayo:** {fecha}",
        f"- **Commit verificado:** `{commit}`",
        "- **Motor diagnóstico:** determinista en Python (1.º a 8.º básico) + apoyo RAG en modo `simulado`",
        f"- **Duración técnica de los 5 pasos:** `{total_seg} s` (narración objetivo en vivo: ~2 minutos)",
        "",
        "## Resultados observados paso a paso",
        "",
        "| Paso | HTTP | Duración (ms) | Evidencia observada |",
        "|---|---:|---:|---|",
    ]
    for p in pasos:
        lineas.append(f"| {p['paso']} | `{p['status']}` | {p['ms']} | {p['resumen']} |")

    lineas.extend([
        "",
        "## Nota de contingencia",
        "Este respaldo corresponde a una ejecución real observada sobre SIGRA 2.0 y puede repetirse sin red ejecutando `python scripts/ensayo_demo.py`.",
    ])

    destino = RAIZ / "docs" / "demo_respaldo.md"
    destino.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"Ensayo completado en {total_seg} s. Respaldo guardado en {destino}")


if __name__ == "__main__":
    main()
