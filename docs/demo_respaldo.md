# Respaldo de Demostración — SIGRA 2.0 (Gate 3)

- **Fecha de ensayo:** 2026-12-09 22:04:16 UTC
- **Commit verificado:** `89518e2`
- **Motor diagnóstico:** determinista en Python (1.º a 8.º básico) + apoyo RAG en modo `simulado`
- **Duración técnica de los 5 pasos:** `0.164 s` (narración objetivo en vivo: ~2 minutos)

## Resultados observados paso a paso

| Paso | HTTP | Duración (ms) | Evidencia observada |
|---|---:|---:|---|
| 1. Salud y cobertura curricular 1.º-8.º (GET /salud) | `200` | 34 | cursos=[1, 2, 3, 4, 5, 6, 7, 8], total_oas=182, total_preguntas=364 |
| 2. Mapa curricular de 6.º básico (GET /mapa-curricular?curso=6) | `200` | 20 | oas_entrada=['MA05 OA 04', 'MA05 OA 08', 'MA05 OA 15', 'MA05 OA 22'], grafo_sin_ciclos=True, nodos=41 |
| 3. Diagnóstico adaptativo 6.º básico (iniciar + responder + resultado) | `200` | 22 | ruta=MA05 OA 04 -> MA04 OA 06 -> MA05 OA 04 (retorno) -> MA04 OA 05 -> MA05 OA 08 -> MA05 OA 15 | punto_partida=MA05 OA 04 |
| 4. Explicación posterior con RAG y fuentes (POST /diagnosticos/{id}/explicacion) | `200` | 83 | modo=simulado | fuentes=['niveles/nivel_5_basico.md'] | trace_id=9dafb1a8bb24 |
| 5. Validación estricta y privacidad (HTTP 422) | `422 / 422` | 2 | curso_9=entrada_invalida | campo_extra=entrada_invalida |

## Nota de contingencia
Este respaldo corresponde a una ejecución real observada sobre SIGRA 2.0 y puede repetirse sin red ejecutando `python scripts/ensayo_demo.py`.
