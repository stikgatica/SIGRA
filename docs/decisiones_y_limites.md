# Decisiones de Arquitectura, Limitaciones y Transferencia — SIGRA 2.0 (Bloque 45)

## 1. Decisiones de arquitectura registradas

| Decisión | Alternativa descartada | Por qué se eligió esta opción | Evidencia |
|---|---|---|---|
| **Motor adaptativo determinista en Python (reglas + grafo acíclico de OA)** | Delegar en Gemini la selección de preguntas y el nivel del estudiante | Garantiza trazabilidad pedagógica exacta, cero alucinación de OA, control estricto anti-ciclos y reproducibilidad total. | `sigra/mapa_curricular.py`, `sigra/motor_adaptativo.py`, `tests/test_diagnostico_adaptativo.py` |
| **Reestructuración propia de SIGRA en 6 Familias Diagnósticas y 18 Subcampos** | Replicar taxonomías de terceros o encadenar OA consecutivos artificialmente | Separa naturales y enteros del salto hacia racionales, proporcionalidad y potencias; integra magnitudes cotidianas con geometría métrica; mantiene 100% de trazabilidad con las Bases Curriculares y Programas de Estudio del MINEDUC Chile (`curriculumnacional.cl`), conservando sus 5 ejes oficiales y 4 habilidades transversales. | `data/curriculo/taxonomia_sigra.json`, `data/curriculo/mapa_global.json`, `docs/matriz_cobertura_sigra.md` |
| **Separar 1.º–6.º (`fundamentado_bases_mineduc`) de 7.º–8.º (`pendiente_revision_docente`)** | Tratar todas las relaciones de segundo ciclo como cerradas sin revisión docente | Transparenta que las relaciones de progresión de 7.º y 8.º básico articuladas desde las Bases Curriculares requieren revisión por docentes de aula antes de uso institucional. | `sigra/mapa_curricular.py`, `docs/mapa_curricular.md` |
| **Dos variantes por OA y regla de no-conclusión con 1 intento** | Clasificar al estudiante con 1 sola pregunta por OA | Un error aislado puede ser distracción y un acierto aislado puede ser azar; exigir confirmación mejora la validez diagnóstica y habilita `evidencia_insuficiente`. | `test_error_aislado_no_desciende_y_acierto_aislado_no_certifica_dominio` |
| **RAG + Gemini reservado a explicación pedagógica posterior con fuentes** | Chatbot libre como núcleo de la aplicación | Aporta explicación respaldada sobre el punto de partida sugerido sin mezclar generación probabilística con la decisión diagnóstica. | `POST /diagnosticos/{id}/explicacion` |
| **Sin datos personales y rechazo de campos extra (`extra="forbid"`)** | Pedir nombre/RUT del estudiante y guardar historial en BD | Reduce riesgos de privacidad escolar y mantiene la arquitectura simple con sesiones en memoria. | `sigra/esquemas.py`, `sigra/trazas.py` |
| **Informe descargable 100 % local en el navegador (`Blob` + `window.print()`)** | Enviar el nombre del estudiante a la API para generar y descargar el informe desde el backend | Privacidad por diseño: el nombre del estudiante nunca viaja a la API, a los logs ni a Gemini, y el contrato Pydantic sigue rechazando campos extra con HTTP `422`. | `interfaz/main.py`, `sigra/esquemas.py`, `tests/test_api_contratos.py` |
| **Dos servicios en Docker Compose (`api` + `interfaz`)** | Monolito o frontend React | Mantiene HTML/JS puro fácil de defender, separa motor/API de la interfaz y asegura despliegue reproducible desde clon limpio. | `Dockerfile`, `interfaz/Dockerfile`, `compose.yaml` |

## 2. Limitaciones declaradas con honestidad
1. **Validación docente de 7.º y 8.º básico:** los **36 OA** de 7.º y 8.º básico están articulados a partir de las Bases Curriculares oficiales del MINEDUC Chile (`curriculumnacional.cl`), pero sus relaciones de prerrequisito y retroceso permanecen marcadas explícitamente como `pendiente_revision_docente`.
2. **Sesiones en memoria:** las sesiones diagnósticas viven en RAM mientras corre la API (suficiente para diagnóstico puntual sin cuentas de usuario, pero se reinician si se reinicia el contenedor).
3. **Docker y Gemini en vivo:** durante la generación automatizada local, Docker Desktop estaba detenido y no se inyectó una `GEMINI_API_KEY` real; ambas pruebas quedan indicadas en [registro_ejecucion.md](registro_ejecucion.md).

## 3. Prueba de transferencia con otra persona (Bloque 45)
- **Estado actual:** **PENDIENTE.**
- No se ha realizado aún la prueba con un compañero siguiendo solo `README.md` y `docs/api.md`; no se inventa su participación.

## 4. Reestructuración curricular propia de SIGRA y trazabilidad de fuentes oficiales

El **Mapa de Progresión Curricular SIGRA** (`data/curriculo/mapa_global.json`, consolidado con **182 OA** y **364 preguntas diagnósticas**) se fundamenta exclusivamente en las **Bases Curriculares y Programas de Estudio de Matemática 1.º a 8.º básico del MINEDUC Chile (`https://www.curriculumnacional.cl/`)** y estructura el diagnóstico mediante **6 Familias Diagnósticas** y **18 Subcampos** propios:

1. **Sentido Numérico y Operaciones (Naturales y Enteros):** sistema de numeración natural, cálculo y estructura aditiva, cálculo y estructura multiplicativa.
2. **Racionales, Proporcionalidad y Potencias:** fracciones y decimales, operatoria racional, razones, porcentajes y potencias.
3. **Patrones, Álgebra y Funciones:** patrones y generalización, ecuaciones e inecuaciones, relaciones y funciones.
4. **Espacio, Formas y Transformaciones:** ubicación y plano cartesiano, figuras 2D/3D y relaciones, simetría, congruencia e isometrías.
5. **Magnitudes y Geometría Métrica:** tiempo, longitud y masa; ángulos y polígonos; perímetro, área y volumen.
6. **Datos, Estadística y Probabilidad:** recolección y representación de datos, medidas estadísticas y análisis, aleatoriedad, probabilidad y combinatoria.

### Decisiones pedagógicas trazadas para revisión docente
1. **Articulación 7.º y 8.º básico (`pendiente_revision_docente`):** los 19 OA de 7.º básico y 17 OA de 8.º básico (36 OA en total) conectan de forma explícita con prerrequisitos de primer ciclo y 5.º–6.º básico para permitir retrocesos diagnósticos sin saltos bruscos; quedan marcados para validación por especialistas en Didáctica de la Matemática.
2. **Conexiones transversales entre Familias Diagnósticas:** el mapa incorpora conexiones transversales (por ejemplo, entre *Sentido Numérico*, *Magnitudes y Geometría Métrica*, *Patrones, Álgebra y Funciones* y *Datos, Estadística y Probabilidad*) para modelar dependencias reales entre áreas matemáticas.
3. **Frontera con Educación Parvularia y OA fundacionales:** los OA iniciales de 1.º básico que no poseen un OA escolar previo en 1.º–8.º básico declaran explícitamente sus `habilidades_fundamentales_ingreso`, garantizando que cualquier ruta de retroceso desemboque en aprendizajes fundamentales verificables sin referencias externas rotas.
4. **Rutas de retroceso principal, alternativo y por error:** cada OA no fundacional cuenta con `oa_retroceso_principal`, `oa_retroceso_alternativos` y detección de dificultad por distractor (`errores_por_respuesta`), verificados automáticamente por `scripts/auditar_mapa_sigra.py` (ver [matriz_cobertura_sigra.md](matriz_cobertura_sigra.md)).
