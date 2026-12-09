# Mapa de Progresión Curricular SIGRA e Informe de Cobertura — SIGRA 2.0 (1.º a 8.º básico)

Fuente oficial: **Bases Curriculares y Programas de Estudio de Matemática (MINEDUC Chile, `curriculumnacional.cl`)**. SIGRA 2.0 organiza el currículo oficial en una taxonomía diagnóstica propia de **6 Familias Diagnósticas** y **18 Subcampos**, conservando los cinco ejes curriculares oficiales del MINEDUC y sus cuatro habilidades transversales. Las relaciones de 1.º a 6.º básico se declaran como `fundamentado_bases_mineduc` y las de 7.º y 8.º básico se marcan explícitamente como **`pendiente_revision_docente`**.

## 1. Resumen cuantitativo verificado (`data/curriculo/mapa_global.json`)
- **Cursos cubiertos:** 8 niveles (`1.º` a `8.º` básico).
- **Objetivos de Aprendizaje (OA) oficiales integrados:** **182 OA** (cobertura 100% de 1.º a 8.º básico).
- **Taxonomía diagnóstica SIGRA:** **6 Familias Diagnósticas** y **18 Subcampos**.
- **Preguntas diagnósticas comprobables:** **364 preguntas** (2 variantes `A` y `B` por cada uno de los 182 OA, con pistas y detección de dificultades por distractor).
- **Guías pedagógicas para RAG con metadatos:** **8 archivos** en `data/corpus/niveles/nivel_1_basico.md` .. `nivel_8_basico.md` (sumados a los 6 documentos temáticos base = **14 documentos** en el corpus).
- **Integridad del grafo:** `0` ciclos, `0` OA aislados, `0` referencias rotas y `0` IDs duplicados (verificado automáticamente por `scripts/auditar_mapa_sigra.py` y detallado en [matriz_cobertura_sigra.md](matriz_cobertura_sigra.md)).

## 2. Cobertura por curso y rutas de entrada al inicio del año escolar

| Curso | OA oficiales en mapa | OA de entrada al diagnóstico | Guía RAG del nivel | Estado de validación |
|---|---:|---|---|---|
| **1.º básico** | 20 | `MA01 OA 06`, `MA01 OA 11`, `MA01 OA 14`, `MA01 OA 19` | `niveles/nivel_1_basico.md` | `fundamentado_bases_mineduc` |
| **2.º básico** | 22 | `MA01 OA 09`, `MA01 OA 11`, `MA01 OA 14`, `MA01 OA 18` | `niveles/nivel_2_basico.md` | `fundamentado_bases_mineduc` |
| **3.º básico** | 26 | `MA02 OA 09`, `MA02 OA 11`, `MA02 OA 13`, `MA02 OA 19` | `niveles/nivel_3_basico.md` | `fundamentado_bases_mineduc` |
| **4.º básico** | 27 | `MA03 OA 08`, `MA03 OA 11`, `MA03 OA 13`, `MA03 OA 21` | `niveles/nivel_4_basico.md` | `fundamentado_bases_mineduc` |
| **5.º básico** | 27 | `MA04 OA 05`, `MA04 OA 08`, `MA04 OA 14`, `MA04 OA 23` | `niveles/nivel_5_basico.md` | `fundamentado_bases_mineduc` |
| **6.º básico** | 24 | `MA05 OA 04`, `MA05 OA 08`, `MA05 OA 15`, `MA05 OA 22` | `niveles/nivel_6_basico.md` | `fundamentado_bases_mineduc` |
| **7.º básico** | 19 | `MA06 OA 02`, `MA06 OA 04`, `MA06 OA 11`, `MA06 OA 18` | `niveles/nivel_7_basico.md` | `pendiente_revision_docente` |
| **8.º básico** | 17 | `MA07 OA 01`, `MA07 OA 03`, `MA07 OA 09`, `MA07 OA 13` | `niveles/nivel_8_basico.md` | `pendiente_revision_docente` |

## 3. Ciclo adaptativo verificado (`sigra/motor_adaptativo.py`)
1. Separa estrictamente `curso_evaluado` (curso registrado del estudiante) de `nivel_contenido_actual` (curso del OA en exploración o reforzamiento temporal).
2. Ante un error aislado: clasifica el error y detecta la dificultad por distractor (`errores_por_respuesta`), entrega pista inmediata y evalúa una variante equivalente (`B`) sin bajar de nivel.
3. Ante error reiterado (`0/2`): guarda el OA original en `pila_retorno` y desciende al prerrequisito prioritario vinculado al error o al `oa_retroceso_principal` (en el mismo nivel o en un curso anterior).
4. Si el prerrequisito principal ya fue dominado y el estudiante vuelve a fallar, explora los prerrequisitos alternativos (`oa_retroceso_alternativos`).
5. Al recuperar el prerrequisito (`2/2`): marca `recuperado_en_reforzamiento` y regresa progresivamente al OA original (`RETORNO::<OA>`) para comprobar la comprensión.
6. Si el OA es fundacional (sin prerrequisito escolar previo), registra explícitamente sus `habilidades_fundamentales_ingreso`. Si se alcanza `max_preguntas` sin cierre concluyente, declara `evidencia_insuficiente`.

## 4. Auditoría y cobertura detallada
- Consulta la matriz generada automáticamente en [matriz_cobertura_sigra.md](matriz_cobertura_sigra.md) mediante `python scripts/auditar_mapa_sigra.py`.
