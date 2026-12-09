# Registro de Ejecución Completa — SIGRA 2.0 (Bloque 41)

## Datos de la ejecución observada
- **Fecha y hora:** 2026-12-08 20:24:05 UTC
- **Commit de SIGRA 2.0:** `660afa0`
- **Entorno:** Python 3.14.8 en Windows
- **Canal de ejecución:** recorrido ASGI sobre `sigra.api:app` e `interfaz.main:app`
- **Motor diagnóstico:** determinista en Python (`sigra/motor_adaptativo.py`)
- **Modo declarado del apoyo RAG posterior:** `simulado` (sin red; respaldo reproducible)

## Qué se observó
1. **`GET /salud` (API):** HTTP `200` → `cursos_habilitados=[1, 2, 3, 4, 5, 6, 7, 8]`, `total_oas=42`, `total_preguntas=84`, `modo_rag="simulado"`.
2. **`GET /mapa-curricular?curso=6`:** devolvió `15` OA conectados sin ciclos.
3. **Diagnóstico adaptativo completo (6.º básico):**
   - Sesión `0e4852c824` cerrada con estado `"completado_con_brechas"` tras `10` preguntas.
   - Ruta recorrida: `MA05 OA 09 → MA05 OA 07 → MA05 OA 09 (retorno) → MA04 OA 09 → MA04 OA 08 → MA04 OA 09 (retorno)`.
   - Punto de partida sugerido: `MA04 OA 09` (4.º básico).
4. **Explicación pedagógica posterior (`POST /diagnosticos/0e4852c824/explicacion`):** HTTP `200`, `modo="simulado"`, `fuentes=['niveles/nivel_5_basico.md', 'niveles/nivel_4_basico.md']`, `trace_id="e7befa5d21b2"`.
5. **Validación estricta (`curso=9`):** HTTP `422`, `codigo="entrada_invalida"`.
6. **Interfaz web (`interfaz/main.py`):** `GET /` respondió HTTP `200` y `GET /salud` confirmó `servicio="sigra-interfaz"`.

## Qué no se probó en esta corrida
- **Explicación posterior con Google Gemini y Chroma en vivo (`SIGRA_MODO=real`):** requiere configurar `GEMINI_API_KEY` personal y acceso de red saliente.
- **Ejecución de contenedores con Docker Desktop:** el motor de Docker Desktop estaba detenido durante esta corrida; debe ejecutarse `docker compose up --build -d` y `python scripts/verificar_sigra.py --con-docker` con Docker activo.
- **Validación docente humana de relaciones de 7.º y 8.º básico** (marcadas como `pendiente_revision_docente`).
- **Prueba de transferencia con otra persona (Bloque 45):** pendiente de coordinar con un compañero.

## Siguiente paso
1. Abrir Docker Desktop y ejecutar `docker compose up --build -d` seguido de `python scripts/verificar_sigra.py --con-docker`.
2. Configurar `GEMINI_API_KEY` en `.env` con `SIGRA_MODO=real` y solicitar la explicación posterior desde `http://127.0.0.1:8080` al terminar un diagnóstico.
