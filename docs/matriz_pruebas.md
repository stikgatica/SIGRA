# Matriz de Pruebas — SIGRA 2.0 (Bloque 42)

Esta matriz cubre los criterios de aceptación de [ficha_funcional.md](ficha_funcional.md) e incluye casos **válidos**, **inválidos**, **de borde** y una prueba de **detección de defectos**. Los resultados esperados se definieron antes de la ejecución a partir del contrato Pydantic (`sigra/esquemas.py`) y los handlers de `sigra/api.py`.

## Escenarios ejecutados (`tests/test_escenarios_b42.py`)

| ID | Tipo | Criterio | Entrada / Condición | Resultado esperado | Resultado observado | Estado |
|---|---|---|---|---|---|---|
| **E01** | Válido | CA-02 | `POST /consultas` con pregunta de fracciones equivalentes, `curso=5`, `k=3` | HTTP `200`, `sin_respaldo=false`, fuente `fracciones_equivalentes.md`, nivel intermedio | HTTP `200`, fuente `fracciones_equivalentes.md`, `intermedio (5.º a 6.º básico)` | Aprobado |
| **E02** | Válido | CA-02, CA-05 | `POST /consultas` sobre ecuaciones de primer grado, `curso=8`, `formato="pista"` | HTTP `200`, formato `pista`, nivel avanzado, fuente `ecuaciones_primer_grado.md` | HTTP `200`, prefijo `Pista:`, nivel `avanzado (7.º a 8.º básico)`, fuente confirmada | Aprobado |
| **E03** | Borde | CA-04 | Pregunta fuera del corpus matemático (*Revolución Francesa*, `curso=6`) | HTTP `200`, `sin_respaldo=true`, `fuentes=[]`, mensaje explícito de abstención | HTTP `200`, `sin_respaldo=true`, `fuentes=[]`, mensaje exacto de abstención | Aprobado |
| **E04** | Borde | CA-03 | Preguntas exactamente en los límites de longitud permitidos (`3` y `500` caracteres) | HTTP `200` en ambos extremos | HTTP `200` en longitud 3 (`"2+2"`) y longitud 500 | Aprobado |
| **E05** | Inválido | CA-03 | Falta campo obligatorio (`curso` omitido o `pregunta` omitida) | HTTP `422`, `codigo="entrada_invalida"` | HTTP `422`, `codigo="entrada_invalida"` en ambos casos | Aprobado |
| **E06** | Inválido | CA-03 | Valores fuera de rango (`curso=0`, `curso=9`, `k=6`, `pregunta` de 501 caracteres) | HTTP `422`, `codigo="entrada_invalida"` | HTTP `422`, `codigo="entrada_invalida"` en los 4 casos | Aprobado |
| **E07** | Borde operativo | CA-06 | `SIGRA_MODO=real` sin `GEMINI_API_KEY` configurada | HTTP `503`, `codigo="motor_no_disponible"`, sin fallback silencioso a simulado | HTTP `503`, `codigo="motor_no_disponible"`, mensaje indica falta de `GEMINI_API_KEY` | Aprobado |
| **E08** | Detección de defecto | CA-02, CA-07 | Doble de LLM defectuoso que inventa la cita `[9]` cuando solo existe `[1]` | El motor detecta la cita inexistente y se abstiene (`sin_respaldo=true`, `fuentes=[]`) | El motor rechazó la respuesta defectuosa y devolvió abstención con `fuentes=[]` | Aprobado |

## Cobertura completa de la suite actual
- **Diagnóstico adaptativo (`tests/test_diagnostico_adaptativo.py`):** valida el motor determinista, el grafo acíclico de OA, las variantes por OA, la regla de no-conclusión con 1 intento (`evidencia_insuficiente`), el descenso a prerrequisitos y la selección del punto de partida sugerido.
- **Progresión curricular y RAG por niveles (`tests/test_progresion_y_rag_niveles.py`):** comprueba la progresión por niveles (1.º a 8.º básico), el estado de validación de relaciones y la recuperación pedagógica contextualizada con fuentes.
- **Pruebas de contrato HTTP (`tests/test_api_contratos.py`):** valida `/salud`, `/temas`, rechazo estricto de campos extra (`extra="forbid"`, HTTP `422`) y tipos no estrictos (`curso="5"`), `404`, `405`, `503` y respuesta HTML de `interfaz/main.py`.
- **Escenarios funcionales (`tests/test_escenarios_b42.py`):** cubre los escenarios válidos, inválidos, de borde y detección de defectos detallados en la tabla superior (E01–E08).
- **Pruebas parciales de motor y RAG (`tests/test_motor_y_rag.py`):** comprueba la carga del corpus con firma SHA-256, recuperación por tema, adaptación por curso, distinción entre `explicacion` y `pista`, flujo `real` con doble local y error explícito sin clave.
- **Pruebas de seguridad (`tests/test_seguridad_b43.py`):** verifica los controles de seguridad y privacidad descritos en [matriz_riesgos.md](matriz_riesgos.md).

## Ejecución verificada
- Comando ejecutado: `.\.venv\Scripts\python.exe -m pytest -q` (sobre los 6 archivos de prueba).
- Resultado real observado: **61 passed in 2.48s** (Python 3.14.8, pytest 9.2.0).

## Qué NO cubre esta matriz automatizada
- No realiza llamadas de red reales a la API de Google Gemini ni verifica la calidad semántica de respuestas generadas en vivo por Gemini (para evitar costos y dependencia de red en pruebas unitarias). Esa verificación requiere configurar una `GEMINI_API_KEY` válida y ejecutar el flujo manual o en contenedores con `SIGRA_MODO=real`.
