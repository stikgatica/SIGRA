# Matriz de Cobertura y Auditoría Curricular — SIGRA 2.0

Documento generado automáticamente por `scripts/auditar_mapa_sigra.py` a partir de `data/curriculo/mapa_global.json` (fuente oficial: Bases Curriculares y Programas de Estudio de Matemática 1.º a 8.º básico, MINEDUC Chile, `curriculumnacional.cl`).

## 1. Resumen de las 10 validaciones obligatorias y auditoría de propiedad intelectual

| # | Validación | Estado | Evidencia verificada |
|---:|---|---|---|
| 1 | Cobertura 100% de OA oficiales (1.º a 8.º básico) | **OK (100%)** | 182/182 OA, 8 cursos (1.º-8.º), 6 Familias Diagnósticas y 18 Subcampos |
| 2 | Ausencia de OA aislados | **OK (100%)** | 0 OA aislados |
| 3 | Rutas de retroceso + habilidades fundamentales de ingreso | **OK (100%)** | 170 OA con retroceso principal, 12 OA fundacionales con habilidades de ingreso, 0 incumplimientos |
| 4 | Existencia de rutas alternativas de retroceso | **OK (100%)** | 175 OA con rutas alternativas (357 enlaces), 0 inválidos |
| 5 | Conexiones transversales entre las 6 Familias Diagnósticas | **OK (100%)** | 287 conexiones transversales cubriendo 6/6 Familias Diagnósticas, 0 inválidas |
| 6 | Coherencia de prerrequisitos (sin cursos superiores) | **OK (100%)** | 0 prerrequisitos de curso superior |
| 7 | Ausencia de referencias inexistentes y duplicadas | **OK (100%)** | 0 referencias inexistentes/autorreferencias, 0 duplicados |
| 8 | Ausencia de ciclos infinitos (DFS en retroceso y prerrequisitos) | **OK (100%)** | 0 ciclos detectados por DFS |
| 9 | Alcance de aprendizajes fundamentales desde cualquier OA | **OK (100%)** | 182/182 OA alcanzan aprendizajes fundamentales |
| 10 | Disponibilidad de >= 2 preguntas diagnósticas por OA y retroceso | **OK (100%)** | 182/182 OA con >=2 preguntas (364 preguntas totales), 0 insuficientes |
| IP | Auditoría de propiedad intelectual (sin términos residuales de terceros) | **OK (0 ocurrencias)** | 0 ocurrencias encontradas |

## 2. Matriz de cobertura por curso (1.º a 8.º básico)

| Curso | OA | Conex. verticales | Conex. horizontales | Conex. transversales | Prerrequisitos directos | OA con retroceso | OA fundacionales | Preguntas diagnósticas | Pendientes revisión docente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1.º básico** | 20 | 32 | 26 | 30 | 15 | 8 | 12 | 40 | 0 |
| **2.º básico** | 22 | 66 | 28 | 31 | 37 | 22 | 0 | 44 | 0 |
| **3.º básico** | 26 | 72 | 33 | 35 | 45 | 26 | 0 | 52 | 0 |
| **4.º básico** | 27 | 78 | 39 | 37 | 47 | 27 | 0 | 54 | 0 |
| **5.º básico** | 27 | 72 | 35 | 37 | 50 | 27 | 0 | 54 | 0 |
| **6.º básico** | 24 | 54 | 33 | 40 | 40 | 24 | 0 | 48 | 0 |
| **7.º básico** | 19 | 49 | 25 | 38 | 34 | 19 | 0 | 38 | 19 |
| **8.º básico** | 17 | 35 | 16 | 39 | 32 | 17 | 0 | 34 | 17 |
| **TOTAL (1.º–8.º)** | **182** | **458** | **235** | **287** | **300** | **170** | **12** | **364** | **36** |

## 3. Matriz de cobertura por Familia Diagnóstica SIGRA (6 familias)

| Familia Diagnóstica SIGRA | Subcampos | OA principales | Conex. transversales | Preguntas diagnósticas | Pendientes revisión docente |
|---|---:|---:|---:|---:|---:|
| **Sentido Numérico y Operaciones (Naturales y Enteros)** (`sentido_numerico_y_operaciones`) | 3 | 48 | 53 | 96 | 2 |
| **Racionales, Proporcionalidad y Potencias** (`racionales_proporcionalidad_y_potencias`) | 3 | 27 | 46 | 54 | 8 |
| **Patrones, Álgebra y Funciones** (`patrones_algebra_y_funciones`) | 3 | 22 | 43 | 44 | 9 |
| **Espacio, Formas y Transformaciones** (`espacio_formas_y_transformaciones`) | 3 | 25 | 46 | 50 | 5 |
| **Magnitudes y Geometría Métrica** (`magnitudes_y_geometria_metrica`) | 3 | 32 | 54 | 64 | 4 |
| **Datos, Estadística y Probabilidad** (`datos_estadistica_y_probabilidad`) | 3 | 28 | 45 | 56 | 8 |

## 4. Desglose por Subcampo Diagnóstico SIGRA (18 subcampos)

| Familia Diagnóstica | Subcampo (`id`) | Cursos cubiertos | OA | Preguntas diagnósticas |
|---|---|---|---:|---:|
| Sentido Numérico y Operaciones (Naturales y Enteros) | `sistema_numeracion_natural` | 1.º–5.º | 17 | 34 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | `calculo_y_estructura_aditiva` | 1.º–7.º | 15 | 30 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | `calculo_y_estructura_multiplicativa` | 2.º–8.º | 16 | 32 |
| Racionales, Proporcionalidad y Potencias | `fracciones_y_decimales` | 3.º–6.º | 9 | 18 |
| Racionales, Proporcionalidad y Potencias | `operatoria_racional` | 4.º–8.º | 11 | 22 |
| Racionales, Proporcionalidad y Potencias | `razones_porcentajes_y_potencias` | 6.º–8.º | 7 | 14 |
| Patrones, Álgebra y Funciones | `patrones_y_generalizacion` | 1.º–6.º | 6 | 12 |
| Patrones, Álgebra y Funciones | `ecuaciones_e_inecuaciones` | 1.º–8.º | 13 | 26 |
| Patrones, Álgebra y Funciones | `relaciones_y_funciones` | 7.º–8.º | 3 | 6 |
| Espacio, Formas y Transformaciones | `ubicacion_y_plano_cartesiano` | 1.º–7.º | 6 | 12 |
| Espacio, Formas y Transformaciones | `figuras_2d_3d_y_relaciones` | 1.º–8.º | 11 | 22 |
| Espacio, Formas y Transformaciones | `simetria_congruencia_e_isometrias` | 3.º–8.º | 8 | 16 |
| Magnitudes y Geometría Métrica | `tiempo_longitud_y_masa` | 1.º–5.º | 14 | 28 |
| Magnitudes y Geometría Métrica | `angulos_y_poligonos` | 3.º–7.º | 8 | 16 |
| Magnitudes y Geometría Métrica | `perimetro_area_y_volumen` | 3.º–8.º | 10 | 20 |
| Datos, Estadística y Probabilidad | `recoleccion_y_representacion_datos` | 1.º–6.º | 11 | 22 |
| Datos, Estadística y Probabilidad | `medidas_estadisticas_y_analisis` | 5.º–8.º | 7 | 14 |
| Datos, Estadística y Probabilidad | `aleatoriedad_probabilidad_y_combinatoria` | 2.º–8.º | 10 | 20 |
