# Ficha Funcional y Arquitectura — SIGRA 2.0

## 1. Problema y objetivo
**SIGRA 2.0 (Sistema Inteligente de Generación de Rutas de Aprendizaje)** es una plataforma de **evaluaciones diagnósticas adaptativas de Matemática al comienzo del año escolar, por curso (1.º a 8.º básico)**. Su propósito es apoyar a docentes y estudiantes en la identificación de brechas en aprendizajes de entrada y sugerir un punto de partida concreto para el reforzamiento, sin emitir calificaciones oficiales ni almacenar datos personales.

## 2. Alcance funcional real (1.º a 8.º básico)

### Qué SÍ hace SIGRA 2.0
- **Mapa de Progresión Curricular SIGRA verificado (`sigra/mapa_curricular.py`):** 182 Objetivos de Aprendizaje (OA) oficiales de las Bases Curriculares de Matemática del MINEDUC (Chile, `curriculumnacional.cl`), organizados en **6 Familias Diagnósticas** y **18 Subcampos**, estructurados como grafo dirigido acíclico (sin ciclos) de 1.º a 8.º básico.
  - **1.º a 6.º básico:** relaciones fundamentadas en las Bases Curriculares y Programas de Estudio MINEDUC (`estado_validacion = "fundamentado_bases_mineduc"`).
  - **7.º y 8.º básico:** relaciones articuladas desde las Bases Curriculares y marcadas explícitamente como `estado_validacion = "pendiente_revision_docente"`.
- **Banco de preguntas comprobables (`sigra/banco_preguntas.py`):** 364 ítems matemáticos (2 variantes `A` y `B` por cada uno de los 182 OA) con corrección determinista en Python, pistas e identificación de dificultad por distractor.
- **Motor diagnóstico adaptativo (`sigra/motor_adaptativo.py`):**
  - Un **error aislado** no establece brecha: presenta una segunda variante del mismo OA.
  - Un **acierto aislado** no certifica dominio: exige 2 aciertos consistentes; 1 acierto y 1 error se registra como `en_desarrollo_requiere_verificacion`.
  - Ante **errores reiterados (0/2)**, marca el OA como `requiere_apoyo` y desciende a los prerrequisitos directos validados aún no evaluados.
  - Previene ciclos y declara explícitamente `evidencia_insuficiente` si no existe una variante disponible o se alcanza `max_preguntas` sin cierre concluyente.
- **Informe diagnóstico orientador:** entrega ruta recorrida, OA evaluados, respuestas y evidencias, aprendizajes que requieren apoyo y **punto de partida sugerido para reforzamiento**.
- **Apoyo pedagógico posterior con RAG/Gemini (`sigra/motor.py` y `sigra/rag.py`):** opcional y separado del motor adaptativo; explica el punto de partida sugerido citando documentos del corpus (`data/corpus/`), absteniéndose sin respaldo y respondiendo HTTP `503` si falta `GEMINI_API_KEY` en modo real.
- **Privacidad y seguridad:** no solicita ni guarda datos personales de estudiantes; trazas JSONL sin textos sensibles; validación estricta Pydantic v2 (`extra="forbid"`).

### Qué NO hace SIGRA 2.0 (exclusiones honestas)
- No constituye una calificación oficial ni reemplaza el juicio pedagógico docente.
- No cubre aún la validación institucional en terreno de las relaciones de 7.º y 8.º básico, que permanecen marcadas como `pendiente_revision_docente`.
- No usa Gemini/RAG para inventar OA ni para decidir el nivel diagnóstico del estudiante.

## 3. Criterios de aceptación verificables
1. **CA-01 (Cobertura y aciclidad):** el mapa curricular cubre `1.º` a `8.º` básico, no tiene ciclos (`verificar_grafo_sin_ciclos() == True`) y cada OA posee ≥ 2 variantes.
2. **CA-02 (Reglas pedagógicas):** 1 error aislado solicita variante `B`; 1 acierto + 1 error no certifica dominio; 0/2 desciende al prerrequisito validado.
3. **CA-03 (Evidencia insuficiente):** ante falta de variante disponible o límite de preguntas sin cierre, devuelve `evidencia_insuficiente`.
4. **CA-04 (Informe completo sin datos personales):** devuelve ruta recorrida, OA evaluados, evidencias, brechas, punto de partida y aviso de no calificación oficial; rechaza campos extra con HTTP `422`.
5. **CA-05 (Apoyo RAG separado y transparente):** `POST /diagnosticos/{id}/explicacion` cita fuentes del corpus en modo simulado o real, y devuelve `503` si falta `GEMINI_API_KEY` en modo real sin alterar el diagnóstico.
6. **CA-06 (Contenedores reproducibles):** `compose.yaml` levanta `api` (`8000`) e `interfaz` (`8080`) con usuarios no-root y `HEALTHCHECK` desde un clon limpio.
