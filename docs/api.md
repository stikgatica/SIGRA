# Documentación de la API — SIGRA 2.0 (Bloque 45)

La API está construida con **FastAPI** y **Pydantic v2** (`sigra/api.py`, `sigra/esquemas.py`). Documentación interactiva Swagger disponible en `http://127.0.0.1:8000/docs`.

---

## 1. Endpoints principales de diagnóstico adaptativo

### `GET /salud`
Informa estado operativo, cursos habilitados (`1..8`), total de OA (`22`), total de preguntas (`44`) y modo del apoyo RAG (`simulado` o `real`).
```json
{
  "estado": "ok",
  "servicio": "sigra-api",
  "modo_rag": "simulado",
  "cursos_habilitados": [1, 2, 3, 4, 5, 6, 7, 8],
  "total_oas": 22,
  "total_preguntas": 44,
  "corpus_documentos": 6,
  "indice_disponible": false,
  "clave_gemini_configurada": false
}
```

### `GET /mapa-curricular` (opcional `?curso=6`)
Devuelve el mapa de progresión curricular verificado, confirmación `grafo_sin_ciclos: true`, rutas de entrada por curso y fichas de cada OA (curso, eje, habilidad, fuente oficial, prerrequisitos y `estado_validacion`).

### `POST /diagnosticos/iniciar`
Inicia una sesión diagnóstica adaptativa para un curso (`1` a `8`) con tope anti-ciclo `max_preguntas` (`2` a `14`, por defecto `10`). Rechaza campos extra (por ejemplo nombres o datos personales) con HTTP `422`.
- **Entrada:** `{"curso": 6, "max_preguntas": 10}`
- **Salida (`200 OK`):** `sesion_id`, `curso_evaluado`, `finalizada`, `preguntas_respondidas`, `ruta_recorrida` y `pregunta_actual` (sin exponer la respuesta correcta).

### `POST /diagnosticos/{sesion_id}/responder`
Recibe `{"respuesta": "3/4"}`, evalúa de forma determinista, aplica las reglas adaptativas (variante ante primer intento, descenso a prerrequisito ante 0/2, límite de preguntas y `evidencia_insuficiente`) y devuelve la siguiente pregunta o el `resultado` final.
- **Errores:** `404` (`sesion_no_encontrada`), `409` (`sesion_finalizada`), `422` (`entrada_invalida`).

### `GET /diagnosticos/{sesion_id}/resultado`
Devuelve el informe diagnóstico orientador: `estado_diagnostico`, `ruta_recorrida`, `oas_evaluados`, `evidencias`, `aprendizajes_con_apoyo`, `punto_partida_sugerido` y `nota_orientadora` (aclara que no es calificación oficial).

### `POST /diagnosticos/{sesion_id}/explicacion`
Genera una explicación pedagógica posterior para el `punto_partida_sugerido` usando el motor RAG/Gemini con fuentes del corpus. **No altera el diagnóstico.**
- Si no existe brecha en la sesión → `409` (`sin_brecha_para_explicar`).
- Si `SIGRA_MODO=real` y falta `GEMINI_API_KEY` → `503` (`motor_no_disponible`, sin fallback silencioso).

---

## 2. Endpoints auxiliares de apoyo RAG
- `GET /temas`: lista los 6 documentos del corpus de apoyo pedagógico.
- `POST /consultas`: consulta puntual de apoyo con fuentes (conserva validación estricta, filtro de inyección, verificación de citas y trazas sin texto de preguntas).

## 3. Códigos de error uniformes (`ErrorRespuesta`)
| HTTP | `codigo` | Cuándo ocurre |
|---:|---|---|
| `422` | `entrada_invalida` | Curso fuera de `1..8`, respuesta vacía, tipo no estricto o campo extra. |
| `404` | `no_encontrado` / `sesion_no_encontrada` | Ruta o sesión inexistente. |
| `405` | `metodo_no_permitido` | Método HTTP no permitido en la ruta. |
| `409` | `sesion_finalizada` / `sin_brecha_para_explicar` | Conflicto de estado en la sesión. |
| `503` | `motor_no_disponible` | Falta `GEMINI_API_KEY` o falla Gemini/Chroma en modo real. |
| `500` | `error_interno` | Error inesperado sin exponer detalles ni secretos. |
