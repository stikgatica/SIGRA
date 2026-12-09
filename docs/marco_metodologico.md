# Marco Metodológico y Trazabilidad Bibliográfica — SIGRA 2.0

Este documento establece los fundamentos teóricos, las decisiones de implementación propias, los límites de validación actuales y la trazabilidad bibliográfica verificada de **SIGRA 2.0** (Sistema Inteligente de Gestión y Reforzamiento Adaptativo para Matemática de 1.º a 8.º básico en Chile).

---

## 1. Fundamentos metodológicos

El diseño de SIGRA 2.0 articula tres líneas consolidadas en la investigación internacional sobre evaluación formativa en matemática: **Trayectorias de Aprendizaje** (*Learning Trajectories*, LT), **Evaluación Diagnóstica Cognitiva** (*Cognitive Diagnostic Assessment*, CDA) y **Matriz Q** (*Q-Matrix*). Ninguna de ellas se adopta como una caja negra: cada una se traduce en reglas explícitas y auditables acordes con el currículo escolar chileno.

### 1.1 Trayectorias de Aprendizaje (*Learning Trajectories*)

Una trayectoria de aprendizaje describe el recorrido progresivo mediante el cual un estudiante transita desde comprensiones iniciales e intuitivas hacia ideas matemáticas más abstractas y formales. En lugar de concebir el currículo como una lista aislada de temas por curso, este enfoque modela dependencias conceptuales dentro de un mismo nivel y entre niveles consecutivos (Daro, Mosher y Corcoran, 2011; Confrey, Shah y Toutkoushian, 2021).

- **Principios:** progresión gradual, identificación de nodos de entrada y de prerrequisitos críticos, y foco en la comprensión conceptual más que en la memorización aislada de procedimientos.
- **Ventajas:** permite localizar con precisión el punto donde se interrumpe la comprensión de un estudiante y orienta decisiones pedagógicas concretas (qué reforzar antes de avanzar).
- **Limitaciones:** una trayectoria es una hipótesis didáctica sobre secuencias probables de aprendizaje, no un camino único ni rígido. Estudiantes distintos pueden consolidar conceptos en órdenes parcialmente diferentes, y la validez empírica de las rutas requiere comprobación sistemática con datos de aula (Thompson y Nash, 2022).
- **Adaptación al currículo chileno (1.º a 8.º básico):** en Chile, las Bases Curriculares del MINEDUC organizan 182 Objetivos de Aprendizaje (OA) en cinco ejes oficiales (con ajuste de nomenclatura entre 1.º–6.º y 7.º–8.º básico). SIGRA 2.0 utiliza las progresiones implícitas y explícitas de las Bases Curriculares para construir un grafo dirigido acíclico (DAG) que conecta cada OA con sus prerrequisitos directos, alternativos y transversales entre áreas matemáticas.

### 1.2 Evaluación Diagnóstica Cognitiva (*Cognitive Diagnostic Assessment*, CDA)

La evaluación diagnóstica cognitiva busca describir **qué atributos o microhabilidades domina o requiere fortalecer** un estudiante, superando la limitación de las pruebas sumativas tradicionales que solo reportan un puntaje global o un porcentaje de logro general (Zhang et al., 2025; Effatpanah et al., 2026).

- **Principios:** descomposición de un dominio en atributos observables, diseño de ítems vinculados explícitamente a esos atributos y entrega de un perfil diagnóstico multidimensional accionable para el docente.
- **Ventajas:** ofrece retroalimentación específica por habilidad, distingue entre distintos tipos de dificultad y evita resumir el desempeño matemático en una sola etiqueta global.
- **Limitaciones:** en su versión psicométrica avanzada (Modelos de Clasificación Diagnóstica, DCM), exige bancos de ítems calibrados y muestras amplias de estudiantes para estimar parámetros estadísticos con estabilidad. Aplicar modelos probabilísticos sin datos reales de calibración genera falsas precisiones.
- **Adaptación al contexto chileno en SIGRA 2.0:** en la etapa actual de prototipo funcional, SIGRA 2.0 adopta los principios estructurales de CDA mediante **reglas deterministas y transparentes** basadas en evidencia directa de desempeño (aciertos, errores y confirmación en variantes equivalentes), postergando la estimación estadística de modelos DCM para una fase futura de validación empírica en establecimientos escolares.

### 1.3 Matriz Q (*Q-Matrix*)

La Matriz Q es una estructura formal de incidencia que relaciona cada ítem o pregunta de evaluación con los atributos cognitivos o microhabilidades que se requieren para responderlo correctamente (Zhang et al., 2025; Effatpanah et al., 2026).

- **Principios:** cada fila representa un ítem y cada columna (o conjunto referenciado) representa una microhabilidad observable; una entrada activa indica que la resolución del ítem moviliza dicha microhabilidad.
- **Ventajas:** aporta trazabilidad exacta entre lo que el estudiante responde y las inferencias pedagógicas del sistema. La investigación reciente muestra que construir la Matriz Q de manera nativa a partir del currículo y de jerarquías de atributos produce diagnósticos más interpretables que intentar inferirla retrospectivamente sobre pruebas ya existentes (Effatpanah et al., 2026).
- **Limitaciones:** una Matriz Q mal especificada (que omita atributos necesarios o atribuya habilidades irrelevantes) distorsiona el diagnóstico. Por ello, requiere revisión experta de docentes de la disciplina y posterior ajuste empírico.
- **Adaptación en SIGRA 2.0:** SIGRA diseña su propia Matriz Q desde el origen del mapa curricular, vinculando sus preguntas diagnósticas tanto con microhabilidades individuales asociadas a un OA específico como con microhabilidades integradas cuando un ítem demanda coordinar más de un componente.

---

## 2. Implementación original en SIGRA 2.0

SIGRA 2.0 traduce los fundamentos anteriores en una arquitectura determinista, explicable y centrada en la práctica docente al inicio del año escolar.

### 2.1 Organización curricular propia: 182 OA, 6 Familias Diagnósticas, 18 Subcampos y microhabilidades con nodos basales

A partir de los **182 OA oficiales de Matemática de 1.º a 8.º básico** del MINEDUC Chile (`curriculumnacional.cl`), SIGRA 2.0 conserva intactos los cinco ejes oficiales y las cuatro habilidades transversales como metadatos curriculares, pero introduce una taxonomía diagnóstica propia orientada a la detección de brechas y al retroceso selectivo (`data/curriculo/taxonomia_sigra.json` y `data/curriculo/mapa_global.json`):

1. **Sentido Numérico y Operaciones (Naturales y Enteros):**
   - `sistema_numeracion_natural`
   - `calculo_y_estructura_aditiva`
   - `calculo_y_estructura_multiplicativa`
2. **Racionales, Proporcionalidad y Potencias:**
   - `fracciones_y_decimales`
   - `operatoria_racional`
   - `razones_porcentajes_y_potencias`
3. **Patrones, Álgebra y Funciones:**
   - `patrones_y_generalizacion`
   - `ecuaciones_e_inecuaciones`
   - `relaciones_y_funciones`
4. **Espacio, Formas y Transformaciones:**
   - `ubicacion_y_plano_cartesiano`
   - `figuras_2d_3d_y_relaciones`
   - `simetria_congruencia_e_isometrias`
5. **Magnitudes y Geometría Métrica:**
   - `tiempo_longitud_y_masa`
   - `angulos_y_poligonos`
   - `perimetro_area_y_volumen`
6. **Datos, Estadística y Probabilidad:**
   - `recoleccion_y_representacion_datos`
   - `medidas_estadisticas_y_analisis`
   - `aleatoriedad_probabilidad_y_combinatoria`

Esta reorganización responde a criterios diagnósticos concretos: separa el dominio de números naturales y enteros del salto conceptual hacia racionales, proporcionalidad y potencias; y unifica la medición cotidiana con la geometría métrica (ángulos, perímetros, áreas y volúmenes) para trazar líneas continuas de progresión desde 1.º hasta 8.º básico.

Dentro de cada OA, SIGRA 2.0 desagrega el objetivo curricular en **microhabilidades observables** e identifica explícitamente **nodos basales (u OA fundacionales)** en el inicio de la trayectoria escolar. Cuando una ruta de retroceso alcanza un OA fundacional de 1.º básico sin prerrequisito escolar previo dentro de 1.º–8.º básico, el sistema declara explícitamente sus `habilidades_fundamentales_ingreso` (frontera con Educación Parvularia), evitando referencias vacías o ciclos.

### 2.2 Aplicación transparente de CDA con 5 estados diagnósticos

Para evitar tanto la sobre-simplificación binaria ("sabe / no sabe") como la simulación artificial de modelos estadísticos sin datos reales, SIGRA 2.0 clasifica el estado de los OA y microhabilidades mediante **cinco estados diagnósticos explícitos**:

| Estado diagnóstico | Significado operativo | Regla transparente de asignación |
|---|---|---|
| `logrado` | Evidencia consistente de dominio en el nodo evaluado. | Confirmación positiva sin depender de un único acierto aislado (p. ej., resolución correcta confirmada en variantes equivalentes o recuperación verificada tras reforzamiento). |
| `en_desarrollo` | Desempeño parcial o inestable; el estudiante muestra acercamiento pero comete errores o requiere apoyo. | Evidencia mixta entre intentos o avance parcial que requiere consolidación antes de certificar dominio. |
| `requiere_reforzamiento` | Brecha consistente que activa la búsqueda de prerrequisitos. | Fallo reiterado en variantes equivalentes (p. ej., `0/2` en variantes `A` y `B`), lo que activa el descenso controlado hacia `oa_retroceso_principal` o hacia el prerrequisito vinculado al distractor (`errores_por_respuesta`). |
| `evidencia_insuficiente` | No hay información suficiente para emitir un juicio diagnóstico concluyente. | Un solo intento sin confirmación o cierre de la sesión por límite de preguntas (`max_preguntas`) antes de completar la verificación del nodo. |
| `no_evaluado` | El nodo o microhabilidad no fue visitado durante la sesión diagnóstica. | Permanece sin registro de ítems respondidos, evitando inferir dominio o brecha sobre contenidos no observados. |

**Declaración metodológica explícita:** SIGRA 2.0 **no utiliza modelos psicométricos inventados ni probabilidades a posteriori sintéticas** (como parámetros de adivinanza, deslizamiento o probabilidades bayesianas fabricadas sin muestra real). Toda decisión del motor adaptativo (`sigra/motor_adaptativo.py`) es 100 % determinista, reproducible y trazable. La calibración psicométrica mediante DCM jerárquicos queda reservada explícitamente para una fase empírica futura con datos reales de aula.

### 2.3 Construcción y uso de la Matriz Q propia (`data/curriculo/matriz_q.json`)

SIGRA 2.0 construye y mantiene su propia Matriz Q (`data/curriculo/matriz_q.json`) como puente formal entre el banco de preguntas diagnósticas (dos variantes `A` y `B` por OA, con pistas y clasificación de distractores) y las microhabilidades observables del currículo:

- **Microhabilidades individuales:** permiten aislar si el estudiante domina o falla en un componente específico del OA evaluado (por ejemplo, identificar la representación simbólica o aplicar un procedimiento básico) y orientar la retroalimentación inmediata.
- **Microhabilidades integradas:** registran los casos en que una pregunta exige coordinar simultáneamente más de una microhabilidad (por ejemplo, modelar un problema contextualizado y ejecutar un cálculo racional), permitiendo distinguir entre una falla en el concepto central y una dificultad en un prerrequisito auxiliar.
- **Uso en el reporte y en el retroceso:** al responder cada ítem, la Matriz Q permite actualizar el perfil de microhabilidades de manera auditable y respaldar con evidencia concreta tanto el resumen diagnóstico como la explicación pedagógica posterior (generada por RAG sobre guías curriculares del propio repositorio).

### 2.4 Prevención de la clasificación global errónea por brecha localizada

Uno de los riesgos más frecuentes de las pruebas de nivelación tradicionales es etiquetar globalmente a un estudiante en un curso inferior (por ejemplo, "estudiante de 6.º en nivel de 3.º básico") a partir de una dificultad puntual en una sola área. SIGRA 2.0 previene este sesgo por diseño mediante tres mecanismos:

1. **Separación estricta entre `curso_evaluado` y `nivel_contenido_actual`:** el curso formal del estudiante nunca se rebaja ni se reemplaza; `nivel_contenido_actual` indica únicamente el curso al que pertenece el OA que se está explorando o reforzando en una rama puntual.
2. **Diagnóstico desagregado por Familia Diagnóstica y Subcampo:** una brecha en *Racionales, Proporcionalidad y Potencias* no altera el estado ni el nivel de exploración en *Espacio, Formas y Transformaciones* o en *Datos, Estadística y Probabilidad*.
3. **Pila de retorno (`pila_retorno`) y verificación progresiva:** cuando el estudiante desciende a un OA prerrequisito y logra demostrar dominio en él, el motor regresa ordenadamente hacia el OA original (`RETORNO::<OA>`) para comprobar si la brecha ya fue superada, tratando el descenso como un apoyo localizado y transitorio.

---

## 3. Separación explícita de niveles de validación

En concordancia con la literatura sobre validación de sistemas diagnósticos basados en trayectorias y mapas de aprendizaje (Confrey, Shah y Toutkoushian, 2021; Thompson y Nash, 2022), SIGRA 2.0 distingue con transparencia tres niveles independientes de validación y declara honestamente el estado de cada uno en el prototipo actual:

| Nivel de validación | Qué verifica | Estado en SIGRA 2.0 (prototipo Gate 3) | Evidencia o alcance |
|---|---|---|---|
| **1. Validación técnica automatizada** | Integridad estructural del grafo curricular (0 ciclos, 0 nodos aislados, 0 referencias rotas, 0 IDs duplicados), cobertura 100 % de los 182 OA de 1.º a 8.º básico, consistencia de la Matriz Q, auditoría de propiedad intelectual y comportamiento determinista del motor frente a perfiles ficticios y contratos de API. | **Realizada** | Suite automatizada en `scripts/auditar_mapa_sigra.py`, `scripts/verificar_sigra.py` y `tests/` (incluyendo escenarios de perfiles simulados). |
| **2. Revisión pedagógica docente** | Pertinencia didáctica de las relaciones de prerrequisito y retroceso (en especial los 36 OA de 7.º y 8.º básico marcados explícitamente como `pendiente_revision_docente`), calidad de los ítems, validez de los distractores y precisión de la asignación pregunta–microhabilidad en la Matriz Q. | **Pendiente** | Requiere juicio experto de profesoras y profesores de Matemática de Educación Básica y especialistas en Didáctica de la Matemática antes de su uso institucional. |
| **3. Validación empírica en aula y calibración psicométrica** | Comprobación con respuestas reales de estudiantes sobre si las jerarquías propuestas se sostienen empíricamente, ajuste fino de la Matriz Q y eventual estimación de modelos DCM jerárquicos (como HDCM o A-CDM jerárquico) con datos de campo. | **Pendiente (fuera del alcance del prototipo Gate 3)** | Planificada como etapa posterior una vez aprobada la revisión pedagógica docente y obtenidos permisos éticos e institucionales para pilotaje en establecimientos. |

Declarar esta separación evita confundir la **corrección técnica de software** con la **validez pedagógica o psicométrica**, y establece una hoja de ruta verificable para la evolución del sistema.

---

## 4. Referencias bibliográficas verificadas y notas de originalidad / propiedad intelectual

### 4.1 Fuentes curriculares oficiales (MINEDUC Chile)

- **Ministerio de Educación de Chile (MINEDUC) — Unidad de Currículum y Evaluación (UCE).** *Currículum Nacional: Bases Curriculares de Matemática (1.º a 6.º Básico y 7.º Básico a 2.º Medio).* Disponible en: https://www.curriculumnacional.cl/ *(Verificado: portal oficial vigente con los 5 ejes curriculares, 4 habilidades transversales y Objetivos de Aprendizaje de 1.º a 8.º básico; los documentos completos en PDF se consultan directamente en el portal oficial).*
- **Ministerio de Educación de Chile (MINEDUC).** *Aprendo en Línea — Recursos Docentes y Programas de Estudio de Matemática.* Disponible en: https://aprendoenlinea.mineduc.gob.cl/ *(Verificado: plataforma oficial complementaria con Programas de Estudio y orientaciones didácticas alineadas a las Bases Curriculares vigentes).*

### 4.2 Literatura metodológica internacional verificada

> **Nota de transparencia bibliográfica:** Para las siguientes fuentes académicas y técnicas se verificaron en línea su disponibilidad, autoría, año de publicación, medio editorial, identificador oficial (ERIC/DOI/PMC/URL) y resumen temático. En los casos donde no se realizó lectura directa del texto íntegro completo durante la elaboración de este documento, ello se deja explícitamente indicado y solo se consignan aportes respaldados por los metadatos y resúmenes verificados.

1. **Daro, P., Mosher, F. A., & Corcoran, T. B. (2011).** *Learning Trajectories in Mathematics: A Foundation for Standards, Curriculum, Assessment, and Instruction* (CPRE Research Report # RR-68; con contribuciones de J. Barrett, J. Confrey, W. Nagakura, M. Battista, V. Daro, M. Petit, D. Clements, A. Maloney y J. Sarama). Consortium for Policy Research in Education. Registro ERIC `ED519792`. Disponible en: https://eric.ed.gov/?id=ED519792 *(Verificado mediante registro y metadatos oficiales de ERIC; no se accedió a la lectura íntegra del PDF en esta sesión).*
2. **Confrey, J., Shah, M., & Toutkoushian, E. (2021).** *Validation of a Learning Trajectory-Based Diagnostic Mathematics Assessment System as a Trading Zone.* Frontiers in Education (Section: Assessment, Testing and Applied Measurement), 26 de agosto de 2021. DOI: https://doi.org/10.3389/feduc.2021.654353 *(Verificado mediante metadatos oficiales y síntesis pública del artículo de acceso abierto; no se efectuó lectura línea a línea del texto completo).*
3. **Thompson, W. J., & Nash, B. (2022).** *A Diagnostic Framework for the Empirical Evaluation of Learning Maps.* Frontiers in Education, Vol. 6 (2021; publicado en línea el 14 de enero de 2022). DOI: https://doi.org/10.3389/feduc.2021.714736 *(Verificado mediante metadatos oficiales y resumen público; sin lectura del texto completo en esta sesión).*
4. **Zhang, Y., Zhang, L., Zhang, H., & Wu, X. (2025).** *Development of a Computerized Adaptive Assessment and Learning System for Mathematical Ability Based on Cognitive Diagnosis.* Journal of Intelligence, 13(9), 114 (septiembre de 2025). Disponible en PubMed Central: https://pmc.ncbi.nlm.nih.gov/articles/PMC12470637/ *(Verificado mediante registro en PMC/MDPI y resumen estructurado; sin lectura del texto íntegro completo en esta sesión).*
5. **Effatpanah, F., Kunina-Habenicht, O., Bernard, S., Hornung, C., & Sonnleitner, P. (2026).** *Optimizing Large-Scale Mathematical Assessments: Leveraging Hierarchical Attribute Structures and Diagnostic Classification Models for Enhanced Student Diagnostics.* Educational Measurement: Issues and Practice, 45(2), e70016 (marzo de 2026). DOI: https://doi.org/10.1111/emip.70016 *(Verificado mediante metadatos y resumen público; el texto completo puede requerir suscripción editorial y no fue leído íntegramente en esta sesión).*
6. **Student Achievement Partners.** *Coherence Map.* Herramienta digital interactiva para los *Common Core State Standards for Mathematics* (K–12). Disponible en: https://tools.achievethecore.org/coherence-map/ *(Verificado como referencia conceptual abierta sobre visualización de coherencia intra-curso e inter-curso y rastreo de prerrequisitos; SIGRA 2.0 no utiliza el currículo estadounidense ni reproduce sus conexiones ni tareas).*

### 4.3 Notas de originalidad y propiedad intelectual

- **Atribución curricular oficial:** los códigos y denominaciones de los 182 Objetivos de Aprendizaje (OA), los cinco ejes curriculares y las cuatro habilidades transversales pertenecen al marco curricular público del **Ministerio de Educación de Chile (MINEDUC)**, disponibles en `curriculumnacional.cl`.
- **Autoría original de SIGRA 2.0:** la taxonomía de **6 Familias Diagnósticas y 18 Subcampos**, las relaciones del grafo de progresión y retroceso, la definición de microhabilidades y nodos basales, la **Matriz Q** (`data/curriculo/matriz_q.json`), el banco de **364 preguntas diagnósticas** con pistas y distractores, las guías pedagógicas del corpus RAG y las reglas del motor adaptativo son **desarrollo propio del proyecto SIGRA 2.0**.
- **No reproducción de obras de terceros:** SIGRA 2.0 **no copia, traduce ni reproduce ítems de evaluación, mapas de aprendizaje, taxonomías propietarias ni textos protegidos** de plataformas, editoriales o proyectos de terceros. Las fuentes internacionales citadas cumplen exclusivamente un rol de respaldo metodológico y conceptual.
