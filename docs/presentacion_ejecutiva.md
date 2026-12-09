# Presentación Ejecutiva — SIGRA 2.0 (Gate 3)

1. **Portada:** SIGRA 2.0 — Sistema Inteligente de Generación de Rutas de Aprendizaje (Diagnóstico Adaptativo de Matemática, 1.º a 8.º básico).
2. **Problema pedagógico:** Al inicio del año escolar, las pruebas estáticas no muestran en qué prerrequisito se origina una brecha; SIGRA adapta las preguntas según las respuestas para proponer un punto de partida concreto.
3. **Mapa de Progresión Curricular SIGRA (1.º–8.º):** 182 OA oficiales de las Bases Curriculares MINEDUC Chile (`curriculumnacional.cl`) organizados en 6 Familias Diagnósticas y 18 Subcampos; 1.º–6.º `fundamentado_bases_mineduc` y marca explícita `pendiente_revision_docente` en 7.º–8.º; grafo verificado sin ciclos y con 10 validaciones automáticas al 100%.
4. **Motor adaptativo verificable:** 364 preguntas comprobables (variantes A y B por cada uno de los 182 OA); 1 error no define brecha; 1 acierto no certifica dominio; 0/2 desciende al prerrequisito principal o alternativo; salida `evidencia_insuficiente` ante falta de ítems o tope alcanzado.
5. **Arquitectura y rol acotado de IA:** `interfaz` (`:8080`) + `api` (`:8000`) en Docker Compose. Python determinista decide la ruta y brechas; RAG/Gemini queda reservado solo para explicaciones pedagógicas posteriores con fuentes.
6. **Demostración en vivo (~2 min):** Diagnóstico adaptativo completo en 6.º básico + informe de ruta/evidencias + explicación RAG del punto de partida (respaldo en `docs/demo_respaldo.md`).
7. **Pruebas, seguridad y privacidad:** 47 pruebas automatizadas (`pytest`), cobertura de los 8 cursos, validación estricta (`extra="forbid"`), cero datos personales, sin calificaciones oficiales y defensas RAG documentadas.
8. **Límites honestos y próximos pasos:** Revisión docente de relaciones 7.º–8.º, ejecución en vivo con Docker Desktop + `GEMINI_API_KEY` y prueba de transferencia con un compañero.
