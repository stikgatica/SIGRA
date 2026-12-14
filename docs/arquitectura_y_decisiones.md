# Arquitectura, Flujo de Consulta y Decisiones Técnicas — SIGRA 2.0

Este documento resume la arquitectura del sistema, el flujo completo de una consulta y la justificación de las decisiones técnicas principales de **SIGRA 2.0**.

---

## 1. Diagrama de arquitectura

```mermaid
flowchart LR
    U["Navegador (Estudiante / Docente)"] -->|"HTTP :8080 (cookie httponly)"| I["interfaz/main.py (Proxy FastAPI + HTML5 Canvas + KaTeX)"]
    I -->|"HTTP interno red_sigra :8000"| A["sigra/api.py (API FastAPI + Pydantic v2)"]
    A --> MA["sigra/motor_adaptativo.py (182 OA, 364 preguntas, Matriz Q + CDA)"]
    A --> INF["sigra/informes.py (Individual y Grupal Anónimo)"]
    A --> M["sigra/motor.py (Cadena LCEL + Multimodal)"]
    M --> SEG["sigra/seguridad.py (3 capas anti-inyección + citas)"]
    M --> RAG["sigra/rag.py (Retriever Chroma + Respaldo Local)"]
    RAG --> VS[("Volumen sigra_vectorstore (Chroma + SHA-256)")]
    M -->|"SIGRA_MODO=real"| GEM["Google Gemini (gemini-3.5-flash-lite)"]
    M --> LOG["sigra/trazas.py"]
    LOG --> JSONL[("Volumen sigra_logs (logs/sigra_eventos.jsonl)")]
```

---

## 2. Diagrama de flujo de una consulta (de la pregunta a la respuesta)

```mermaid
flowchart TD
    IN["1. Petición HTTP (/consultas, /diagnosticos/explicacion-local o /plan-nivelacion)"] --> VAL["2. Validación Pydantic v2 (tipos, rangos y extra='forbid')"]
    VAL -->|"Inválido"| E422["HTTP 422 ErrorRespuesta JSON"]
    VAL -->|"Válido"| INJ["3. Capa anti-inyección de entrada (detectar_inyeccion)"]
    INJ -->|"Ataque detectado"| BLOQ["Bloqueo seguro + evento JSONL"]
    INJ -->|"Limpio"| RET["4. Recuperación RAG (Chroma as_retriever filtrado por curso del OA; respaldo local ante 429)"]
    RET --> FILT["5. Filtro de inyección indirecta en fragmentos"]
    FILT -->|"Sin fragmentos"| ABST["Abstención honesta (sin_respaldo=True)"]
    FILT -->|"Fragmentos limpios"| LLM["6. Cadena LCEL (ChatPromptTemplate | ChatGoogleGenerativeAI) o HumanMessage multimodal"]
    LLM --> CIT["7. Verificación de citas [1], [1, 2] y sanitización de secretos"]
    CIT -->|"Citas inválidas"| ABST
    CIT -->|"Citas válidas"| OBS["8. Registro JSONL (latencia por etapa, tokens, costo USD, trace_id)"]
    OBS --> OUT["9. Respuesta HTTP 200 JSON con fuentes citadas"]
```

---

## 3. Justificación de decisiones técnicas

| Decisión | Elección en SIGRA 2.0 | Por qué se eligió |
|---|---|---|
| **Técnicas de R3 (2 de 3)** | **Cadena LCEL (`\|`) + RAG (`as_retriever`)** | El flujo de apoyo docente sigue pasos predecibles y auditables (recuperar respaldo curricular → aplicar plantilla `ChatPromptTemplate` → invocar Gemini → verificar citas). No se usó un agente autónomo porque el motor adaptativo determinista en Python ya decide el nivel curricular sin riesgo de alucinación. |
| **Modelo de chat** | `gemini-3.5-flash-lite` | Es la versión vigente más rápida y económica de Gemini, con soporte multimodal nativo para leer los trazos PNG de la pizarra del estudiante. |
| **Modelo de embeddings** | `models/gemini-embedding-001` | Compatible directamente con `langchain-google-genai` y Chroma, sincronizado incrementalmente con firmas **SHA-256** para no reindexar ni duplicar documentos. |
| **`chunk_size` y `solape`** | `900` caracteres / `100` de solape (`dividir_texto_simple`) | Cada OA en el corpus tiene explicación, pasos y errores frecuentes en ~700–1.000 caracteres; `900/100` mantiene intacto el sentido pedagógico de cada sección y reduce a la mitad la cantidad de embeddings frente a `450/60`. |
| **Cantidad de chunks `k`** | `k = 3` (hasta `5` en análisis multi-OA) | Entrega respaldo suficiente (1 a 3 OAs con brecha) manteniendo el prompt compacto, rápido y con bajo consumo de tokens. |
| **Separación de roles y privacidad** | Nombres solo en el navegador + `extra="forbid"` | Los datos personales del estudiante nunca viajan a la API, a los logs `.jsonl` ni a Gemini. |
| **Observabilidad (R12)** | `logs/sigra_eventos.jsonl` | Cada consulta registra `timestamp`, `trace_id`, `consulta_etiqueta` (anónima, sin texto libre del estudiante para proteger privacidad), `pregunta_len`, `latencia_recuperacion_ms`, `latencia_llm_ms`, `latencia_ms`, `tokens_entrada`, `tokens_salida` y `costo_estimado_usd`. |
