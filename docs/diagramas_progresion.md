# Diagramas de Progresión Curricular SIGRA (1.º a 8.º Básico)

Este documento presenta la arquitectura curricular del **Mapa de Progresión Curricular SIGRA v3.0**,
consolidado en [`data/curriculo/mapa_global.json`](../data/curriculo/mapa_global.json) a partir de los
182 Objetivos de Aprendizaje (OA) oficiales de Matemática de 1.º a 8.º básico del MINEDUC Chile.

## 1. Fundamento Pedagógico de la Clasificación SIGRA

SIGRA organiza los 182 OA oficiales de 1.º a 8.º básico en 6 Familias Diagnósticas y 18 Subcampos orientados a la detección precisa de brechas y selección de OA de retroceso al inicio del año escolar. Esta estructura propia separa el dominio de naturales y enteros del salto hacia racionales, proporcionalidad y potencias; integra las magnitudes cotidianas con la geometría métrica (ángulos, áreas y volúmenes de 1.º a 8.º); y conserva los cinco ejes curriculares oficiales del MINEDUC junto con las cuatro habilidades transversales como metadatos.

### Las 6 Familias Diagnósticas y sus 18 Subcampos

| Familia Diagnóstica | OA | Fundacionales | Subcampos (3 por familia) |
| :--- | :---: | :---: | :--- |
| **Sentido Numérico y Operaciones (Naturales y Enteros)** | 48 | 3 | Sistema de Numeración Natural (16), Cálculo y Estructura Aditiva (15), Cálculo y Estructura Multiplicativa (17) |
| **Racionales, Proporcionalidad y Potencias** | 27 | 0 | Fracciones y Decimales (9), Operatoria Racional (11), Razones, Porcentajes y Potencias (7) |
| **Patrones, Álgebra y Funciones** | 22 | 2 | Patrones y Generalización (6), Ecuaciones e Inecuaciones (13), Relaciones y Funciones (3) |
| **Espacio, Formas y Transformaciones** | 25 | 3 | Ubicación y Plano Cartesiano (9), Figuras 2D, 3D y Relaciones (13), Simetría, Congruencia e Isometrías (3) |
| **Magnitudes y Geometría Métrica** | 32 | 3 | Tiempo, Longitud y Masa (14), Ángulos y Polígonos (12), Perímetro, Área y Volumen (6) |
| **Datos, Estadística y Probabilidad** | 28 | 1 | Recolección y Representación de Datos (10), Medidas Estadísticas y Análisis (6), Aleatoriedad, Probabilidad y Combinatoria (12) |

### Convención Visual de los Diagramas

- **Verde (borde sólido grueso):** OA fundacional de ingreso (`oa_retroceso_principal = null`, con `habilidades_fundamentales_ingreso` declaradas).
- **Azul (borde sólido):** OA de 1.º a 6.º básico con estado `fundamentado_bases_mineduc` (146 OA en total, incluyendo los 12 fundacionales).
- **Ámbar (borde punteado):** OA de 7.º y 8.º básico con estado `pendiente_revision_docente` (36 OA en total).
- **Gris (borde punteado):** OA puente proveniente de otra Familia Diagnóstica que actúa como retroceso principal.
- **Flecha sólida (`-->`):** Progresión principal (inversa de `oa_retroceso_principal`).
- **Flecha punteada (`-.->`):** Prerrequisito directo complementario dentro de la familia o enlace puente desde otra familia.

---

## 2. Diagramas por Familia Diagnóstica

### 2.1. Sentido Numérico y Operaciones (Naturales y Enteros) (48 OA)

Comprensión del sistema de numeración decimal, cálculo mental y operatoria aditiva y multiplicativa con naturales y enteros.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_sistema_numeracion_natural["Sistema de Numeración Natural"]
        MA01_OA_01["MA01 OA 01 - Secuencia numérica del 0 al 100"]
        MA01_OA_02["MA01 OA 02 - Números ordinales del 1.º al 10.º"]
        MA01_OA_03["MA01 OA 03 - Lectura y escritura de números de..."]
        MA01_OA_04["MA01 OA 04 - Comparación de números naturales..."]
        MA01_OA_05["MA01 OA 05 - Estimación de cantidades hasta 20"]
        MA01_OA_08["MA01 OA 08 - Agrupación de a 10 (decena) y ele..."]
        MA02_OA_01["MA02 OA 01 - Conteo de números naturales del 0..."]
        MA02_OA_02["MA02 OA 02 - Lectura y escritura de números de..."]
        MA02_OA_03["MA02 OA 03 - Comparación de números naturales..."]
        MA02_OA_04["MA02 OA 04 - Estimación de cantidades hasta 100"]
        MA02_OA_07["MA02 OA 07 - Unidades y decenas en números del..."]
        MA03_OA_02["MA03 OA 02 - Lectura y escritura de números na..."]
        MA03_OA_03["MA03 OA 03 - Comparación y orden de números na..."]
        MA03_OA_05["MA03 OA 05 - Unidades, decenas y centenas en n..."]
        MA04_OA_01["MA04 OA 01 - Números naturales del 0 al 10 000"]
        MA05_OA_01["MA05 OA 01 - Números naturales de más de 6 díg..."]
    end
    subgraph sub_calculo_y_estructura_aditiva["Cálculo y Estructura Aditiva"]
        MA01_OA_06["MA01 OA 06 - Composición aditiva de números de..."]
        MA01_OA_07["MA01 OA 07 - Estrategias de cálculo mental has..."]
        MA01_OA_09["MA01 OA 09 - Adición de números naturales del..."]
        MA01_OA_10["MA01 OA 10 - Relación inversa entre adición y..."]
        MA02_OA_05["MA02 OA 05 - Composición y descomposición adit..."]
        MA02_OA_06["MA02 OA 06 - Estrategias de cálculo mental has..."]
        MA02_OA_08["MA02 OA 08 - Propiedad del elemento neutro (0)..."]
        MA02_OA_09["MA02 OA 09 - Adición de números naturales del..."]
        MA02_OA_10["MA02 OA 10 - Familia de operaciones entre adic..."]
        MA03_OA_04["MA03 OA 04 - Cálculo mental de adiciones y sus..."]
        MA03_OA_06["MA03 OA 06 - Adición de números del 0 al 1000..."]
        MA03_OA_07["MA03 OA 07 - Familia de operaciones entre adic..."]
        MA04_OA_03["MA04 OA 03 - Adición y sustracción de números..."]
        MA04_OA_07["MA04 OA 07 - Problemas rutinarios y no rutinar..."]
        MA07_OA_01["MA07 OA 01 - Números enteros (Z): positivos, c..."]
    end
    subgraph sub_calculo_y_estructura_multiplicativa["Cálculo y Estructura Multiplicativa"]
        MA02_OA_11["MA02 OA 11 - Multiplicación como adición de su..."]
        MA03_OA_01["MA03 OA 01 - Conteo hasta 1000 de 5 en 5, 10 e..."]
        MA03_OA_08["MA03 OA 08 - Tablas de multiplicar hasta 10 ×..."]
        MA03_OA_09["MA03 OA 09 - División en el contexto de las ta..."]
        MA03_OA_10["MA03 OA 10 - Resolución de problemas rutinario..."]
        MA04_OA_02["MA04 OA 02 - Estrategias de cálculo mental par..."]
        MA04_OA_04["MA04 OA 04 - Propiedad absorbente del 0 en la..."]
        MA04_OA_05["MA04 OA 05 - Multiplicación de números de tres..."]
        MA04_OA_06["MA04 OA 06 - División con dividendos de dos dí..."]
        MA05_OA_02["MA05 OA 02 - Estrategias de cálculo mental par..."]
        MA05_OA_03["MA05 OA 03 - Multiplicación de números natural..."]
        MA05_OA_04["MA05 OA 04 - División con dividendos de tres d..."]
        MA05_OA_05["MA05 OA 05 - Cálculos combinados que involucra..."]
        MA05_OA_06["MA05 OA 06 - Problemas rutinarios y no rutinar..."]
        MA06_OA_01["MA06 OA 01 - Factores y múltiplos de números n..."]
        MA06_OA_02["MA06 OA 02 - Cálculos combinados de las cuatro..."]
        MA08_OA_01["MA08 OA 01 - Multiplicación de números enteros..."]
    end

    MA01_OA_03 --> MA01_OA_04
    MA01_OA_01 -.-> MA01_OA_04
    MA01_OA_04 --> MA01_OA_05
    MA01_OA_03 -.-> MA01_OA_05
    MA01_OA_03 --> MA01_OA_06
    MA01_OA_01 -.-> MA01_OA_06
    MA01_OA_06 --> MA01_OA_07
    MA01_OA_01 -.-> MA01_OA_07
    MA01_OA_06 --> MA01_OA_08
    MA01_OA_03 -.-> MA01_OA_08
    MA01_OA_06 --> MA01_OA_09
    MA01_OA_07 -.-> MA01_OA_09
    MA01_OA_09 --> MA01_OA_10
    MA01_OA_06 -.-> MA01_OA_10
    MA01_OA_01 --> MA02_OA_01
    MA01_OA_08 -.-> MA02_OA_01
    MA01_OA_03 --> MA02_OA_02
    MA01_OA_08 -.-> MA02_OA_02
    MA01_OA_04 --> MA02_OA_03
    MA02_OA_02 -.-> MA02_OA_03
    MA01_OA_05 --> MA02_OA_04
    MA02_OA_03 -.-> MA02_OA_04
    MA01_OA_06 --> MA02_OA_05
    MA01_OA_08 -.-> MA02_OA_05
    MA01_OA_07 --> MA02_OA_06
    MA01_OA_10 -.-> MA02_OA_06
    MA01_OA_08 --> MA02_OA_07
    MA02_OA_02 -.-> MA02_OA_07
    MA02_OA_05 -.-> MA02_OA_07
    MA01_OA_09 --> MA02_OA_08
    MA01_OA_06 -.-> MA02_OA_08
    MA01_OA_09 --> MA02_OA_09
    MA02_OA_07 -.-> MA02_OA_09
    MA02_OA_05 -.-> MA02_OA_09
    MA01_OA_10 --> MA02_OA_10
    MA02_OA_09 -.-> MA02_OA_10
    MA02_OA_01 --> MA02_OA_11
    MA02_OA_09 -.-> MA02_OA_11
    MA02_OA_01 --> MA03_OA_01
    MA02_OA_11 -.-> MA03_OA_01
    MA02_OA_02 --> MA03_OA_02
    MA02_OA_07 -.-> MA03_OA_02
    MA02_OA_03 --> MA03_OA_03
    MA03_OA_02 -.-> MA03_OA_03
    MA02_OA_06 --> MA03_OA_04
    MA02_OA_05 -.-> MA03_OA_04
    MA02_OA_09 -.-> MA03_OA_04
    MA02_OA_07 --> MA03_OA_05
    MA03_OA_02 -.-> MA03_OA_05
    MA02_OA_09 --> MA03_OA_06
    MA03_OA_05 -.-> MA03_OA_06
    MA03_OA_04 -.-> MA03_OA_06
    MA02_OA_10 --> MA03_OA_07
    MA03_OA_06 -.-> MA03_OA_07
    MA02_OA_11 --> MA03_OA_08
    MA03_OA_01 -.-> MA03_OA_08
    MA03_OA_08 --> MA03_OA_09
    MA02_OA_11 -.-> MA03_OA_09
    MA03_OA_06 --> MA03_OA_10
    MA03_OA_08 -.-> MA03_OA_10
    MA03_OA_09 -.-> MA03_OA_10
    MA03_OA_05 --> MA04_OA_01
    MA03_OA_02 -.-> MA04_OA_01
    MA03_OA_03 -.-> MA04_OA_01
    MA03_OA_08 --> MA04_OA_02
    MA03_OA_09 -.-> MA04_OA_02
    MA03_OA_06 --> MA04_OA_03
    MA03_OA_05 -.-> MA04_OA_03
    MA03_OA_08 --> MA04_OA_04
    MA03_OA_09 -.-> MA04_OA_04
    MA03_OA_08 --> MA04_OA_05
    MA04_OA_01 -.-> MA04_OA_05
    MA04_OA_02 -.-> MA04_OA_05
    MA03_OA_09 --> MA04_OA_06
    MA04_OA_02 -.-> MA04_OA_06
    MA04_OA_05 -.-> MA04_OA_06
    MA03_OA_10 --> MA04_OA_07
    MA04_OA_03 -.-> MA04_OA_07
    MA04_OA_05 -.-> MA04_OA_07
    MA04_OA_06 -.-> MA04_OA_07
    MA04_OA_01 --> MA05_OA_01
    MA04_OA_02 --> MA05_OA_02
    MA04_OA_05 -.-> MA05_OA_02
    MA04_OA_04 -.-> MA05_OA_02
    MA04_OA_05 --> MA05_OA_03
    MA05_OA_02 -.-> MA05_OA_03
    MA04_OA_06 --> MA05_OA_04
    MA04_OA_05 -.-> MA05_OA_04
    MA04_OA_05 --> MA05_OA_05
    MA04_OA_03 -.-> MA05_OA_05
    MA04_OA_06 -.-> MA05_OA_05
    MA05_OA_03 -.-> MA05_OA_05
    MA04_OA_07 --> MA05_OA_06
    MA05_OA_05 -.-> MA05_OA_06
    MA05_OA_03 -.-> MA05_OA_06
    MA05_OA_04 -.-> MA05_OA_06
    MA05_OA_04 --> MA06_OA_01
    MA04_OA_02 -.-> MA06_OA_01
    MA05_OA_03 -.-> MA06_OA_01
    MA05_OA_06 --> MA06_OA_02
    MA05_OA_05 -.-> MA06_OA_02
    MA05_OA_01 -.-> MA06_OA_02
    MA04_OA_03 --> MA07_OA_01
    MA06_OA_02 -.-> MA07_OA_01
    MA07_OA_01 --> MA08_OA_01
    MA06_OA_02 -.-> MA08_OA_01

    class MA01_OA_01,MA01_OA_02,MA01_OA_03 fundacional
    class MA01_OA_04,MA01_OA_05,MA01_OA_06,MA01_OA_07,MA01_OA_08,MA01_OA_09,MA01_OA_10,MA02_OA_01,MA02_OA_02,MA02_OA_03,MA02_OA_04,MA02_OA_05,MA02_OA_06,MA02_OA_07,MA02_OA_08,MA02_OA_09,MA02_OA_10,MA02_OA_11,MA03_OA_01,MA03_OA_02,MA03_OA_03,MA03_OA_04,MA03_OA_05,MA03_OA_06,MA03_OA_07,MA03_OA_08,MA03_OA_09,MA03_OA_10,MA04_OA_01,MA04_OA_02,MA04_OA_03,MA04_OA_04,MA04_OA_05,MA04_OA_06,MA04_OA_07,MA05_OA_01,MA05_OA_02,MA05_OA_03,MA05_OA_04,MA05_OA_05,MA05_OA_06,MA06_OA_01,MA06_OA_02 oficial
    class MA07_OA_01,MA08_OA_01 revision
```

### 2.2. Racionales, Proporcionalidad y Potencias (27 OA)

Transición desde naturales hacia fracciones, decimales, números racionales, razones, porcentajes, potencias y raíces cuadradas.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_fracciones_y_decimales["Fracciones y Decimales"]
        MA03_OA_11["MA03 OA 11 - Fracciones unitarias y no unitari..."]
        MA04_OA_08["MA04 OA 08 - Fracciones con denominadores 2, 3..."]
        MA04_OA_10["MA04 OA 10 - Fracciones propias menores que la..."]
        MA04_OA_11["MA04 OA 11 - Décimos y centésimos como extensi..."]
        MA05_OA_07["MA05 OA 07 - Fracciones propias y equivalencia..."]
        MA05_OA_08["MA05 OA 08 - Fracciones impropias de denominad..."]
        MA05_OA_10["MA05 OA 10 - Conversión de fracciones con deno..."]
        MA05_OA_11["MA05 OA 11 - Valor posicional hasta la milésim..."]
        MA06_OA_05["MA06 OA 05 - Fracciones impropias y números mi..."]
    end
    subgraph sub_operatoria_racional["Operatoria Racional"]
        MA04_OA_09["MA04 OA 09 - Adición de fracciones con igual d..."]
        MA04_OA_12["MA04 OA 12 - Adición de números decimales hast..."]
        MA05_OA_09["MA05 OA 09 - Adición de fracciones propias con..."]
        MA05_OA_12["MA05 OA 12 - Adición de números decimales hast..."]
        MA05_OA_13["MA05 OA 13 - Resolución de problemas rutinario..."]
        MA06_OA_06["MA06 OA 06 - Adición y sustracción de fraccion..."]
        MA06_OA_07["MA06 OA 07 - Multiplicación de decimales por n..."]
        MA06_OA_08["MA06 OA 08 - Resolución de problemas rutinario..."]
        MA07_OA_02["MA07 OA 02 - Multiplicación de fracciones posi..."]
        MA07_OA_03["MA07 OA 03 - Problemas de multiplicación de fr..."]
        MA08_OA_02["MA08 OA 02 - Conjunto de los números racionale..."]
    end
    subgraph sub_razones_porcentajes_y_potencias["Razones, Porcentajes y Potencias"]
        MA06_OA_03["MA06 OA 03 - Concepto de razón como comparació..."]
        MA06_OA_04["MA06 OA 04 - Concepto de porcentaje como razón..."]
        MA07_OA_04["MA07 OA 04 - Cálculo de porcentajes mediante m..."]
        MA07_OA_05["MA07 OA 05 - Potencias de base 10 con exponent..."]
        MA08_OA_03["MA08 OA 03 - Multiplicación de potencias de ig..."]
        MA08_OA_04["MA08 OA 04 - Concepto de raíz cuadrada exacta..."]
        MA08_OA_05["MA08 OA 05 - Variaciones porcentuales: aumento..."]
    end

    subgraph sub_puente_externo["Puentes desde otras Familias"]
        MA03_OA_09["MA03 OA 09 - Sentido Numérico y Operaciones"]
        MA05_OA_02["MA05 OA 02 - Sentido Numérico y Operaciones"]
    end

    MA03_OA_09 -.-> MA03_OA_11
    MA03_OA_11 --> MA04_OA_08
    MA04_OA_08 --> MA04_OA_09
    MA04_OA_08 --> MA04_OA_10
    MA04_OA_08 --> MA04_OA_11
    MA04_OA_11 --> MA04_OA_12
    MA04_OA_08 --> MA05_OA_07
    MA04_OA_10 --> MA05_OA_08
    MA05_OA_07 -.-> MA05_OA_08
    MA05_OA_07 --> MA05_OA_09
    MA04_OA_09 -.-> MA05_OA_09
    MA04_OA_11 --> MA05_OA_10
    MA05_OA_07 -.-> MA05_OA_10
    MA04_OA_11 --> MA05_OA_11
    MA04_OA_12 --> MA05_OA_12
    MA05_OA_11 -.-> MA05_OA_12
    MA05_OA_09 --> MA05_OA_13
    MA05_OA_12 -.-> MA05_OA_13
    MA05_OA_07 --> MA06_OA_03
    MA06_OA_03 --> MA06_OA_04
    MA05_OA_10 -.-> MA06_OA_04
    MA05_OA_08 --> MA06_OA_05
    MA05_OA_09 --> MA06_OA_06
    MA06_OA_05 -.-> MA06_OA_06
    MA05_OA_12 --> MA06_OA_07
    MA06_OA_06 --> MA06_OA_08
    MA05_OA_13 -.-> MA06_OA_08
    MA06_OA_07 --> MA07_OA_02
    MA06_OA_06 -.-> MA07_OA_02
    MA07_OA_02 --> MA07_OA_03
    MA06_OA_07 -.-> MA07_OA_03
    MA06_OA_04 --> MA07_OA_04
    MA07_OA_02 -.-> MA07_OA_04
    MA05_OA_02 -.-> MA07_OA_05
    MA06_OA_07 -.-> MA07_OA_05
    MA07_OA_03 --> MA08_OA_02
    MA07_OA_05 --> MA08_OA_03
    MA08_OA_03 --> MA08_OA_04
    MA07_OA_04 --> MA08_OA_05
    MA08_OA_02 -.-> MA08_OA_05

    class MA03_OA_11,MA04_OA_08,MA04_OA_09,MA04_OA_10,MA04_OA_11,MA04_OA_12,MA05_OA_07,MA05_OA_08,MA05_OA_09,MA05_OA_10,MA05_OA_11,MA05_OA_12,MA05_OA_13,MA06_OA_03,MA06_OA_04,MA06_OA_05,MA06_OA_06,MA06_OA_07,MA06_OA_08 oficial
    class MA07_OA_02,MA07_OA_03,MA07_OA_04,MA07_OA_05,MA08_OA_02,MA08_OA_03,MA08_OA_04,MA08_OA_05 revision
    class MA03_OA_09,MA05_OA_02 externa
```

### 2.3. Patrones, Álgebra y Funciones (22 OA)

Identificación de regularidades, lenguaje algebraico, resolución de ecuaciones e inecuaciones y modelamiento mediante funciones.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_patrones_y_generalizacion["Patrones y Generalización"]
        MA01_OA_11["MA01 OA 11 - Patrones repetitivos concretos y..."]
        MA02_OA_12["MA02 OA 12 - Patrones numéricos crecientes y d..."]
        MA03_OA_12["MA03 OA 12 - Patrones numéricos en la tabla de..."]
        MA04_OA_13["MA04 OA 13 - Patrones numéricos en tablas de e..."]
        MA05_OA_14["MA05 OA 14 - Sucesiones numéricas y geométricas"]
        MA06_OA_09["MA06 OA 09 - Relación funcional entre columnas..."]
    end
    subgraph sub_ecuaciones_e_inecuaciones["Ecuaciones e Inecuaciones"]
        MA01_OA_12["MA01 OA 12 - Igualdad como equilibrio en una b..."]
        MA02_OA_13["MA02 OA 13 - Igualdad y desigualdad del 0 al 20"]
        MA03_OA_13["MA03 OA 13 - Ecuaciones aditivas de un paso de..."]
        MA04_OA_14["MA04 OA 14 - Ecuaciones de un paso del 0 al 100"]
        MA05_OA_15["MA05 OA 15 - Modelamiento de problemas con ecu..."]
        MA06_OA_10["MA06 OA 10 - Uso de letras para representar nú..."]
        MA06_OA_11["MA06 OA 11 - Ecuaciones de primer grado con un..."]
        MA07_OA_06["MA07 OA 06 - Lenguaje algebraico para generali..."]
        MA07_OA_07["MA07 OA 07 - Términos algebraicos y términos s..."]
        MA07_OA_09["MA07 OA 09 - Ecuaciones lineales ax = b, x/a =..."]
        MA08_OA_06["MA08 OA 06 - Multiplicación de monomios y poli..."]
        MA08_OA_08["MA08 OA 08 - Ecuaciones lineales ax + b = cx +..."]
        MA08_OA_09["MA08 OA 09 - Inecuaciones lineales con coefici..."]
    end
    subgraph sub_relaciones_y_funciones["Relaciones y Funciones"]
        MA07_OA_08["MA07 OA 08 - Proporcionalidad directa y consta..."]
        MA08_OA_07["MA08 OA 07 - Noción de función y cambio lineal..."]
        MA08_OA_10["MA08 OA 10 - Función afín f(x) = mx + c"]
    end

    MA01_OA_11 --> MA02_OA_12
    MA01_OA_12 --> MA02_OA_13
    MA02_OA_12 --> MA03_OA_12
    MA02_OA_13 --> MA03_OA_13
    MA03_OA_12 --> MA04_OA_13
    MA03_OA_13 --> MA04_OA_14
    MA04_OA_13 --> MA05_OA_14
    MA04_OA_14 --> MA05_OA_15
    MA05_OA_14 --> MA06_OA_09
    MA05_OA_14 --> MA06_OA_10
    MA06_OA_09 -.-> MA06_OA_10
    MA05_OA_15 --> MA06_OA_11
    MA06_OA_10 --> MA07_OA_06
    MA07_OA_06 --> MA07_OA_07
    MA06_OA_09 --> MA07_OA_08
    MA06_OA_11 --> MA07_OA_09
    MA07_OA_07 --> MA08_OA_06
    MA07_OA_08 --> MA08_OA_07
    MA07_OA_09 --> MA08_OA_08
    MA07_OA_07 -.-> MA08_OA_08
    MA07_OA_09 --> MA08_OA_09
    MA08_OA_08 -.-> MA08_OA_09
    MA08_OA_07 --> MA08_OA_10

    class MA01_OA_11,MA01_OA_12 fundacional
    class MA02_OA_12,MA02_OA_13,MA03_OA_12,MA03_OA_13,MA04_OA_13,MA04_OA_14,MA05_OA_14,MA05_OA_15,MA06_OA_09,MA06_OA_10,MA06_OA_11 oficial
    class MA07_OA_06,MA07_OA_07,MA07_OA_08,MA07_OA_09,MA08_OA_06,MA08_OA_07,MA08_OA_08,MA08_OA_09,MA08_OA_10 revision
```

### 2.4. Espacio, Formas y Transformaciones (25 OA)

Orientación espacial, plano cartesiano, caracterización de figuras 2D y 3D, construcciones, Teorema de Pitágoras e isometrías.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_ubicacion_y_plano_cartesiano["Ubicación y Plano Cartesiano"]
        MA01_OA_13["MA01 OA 13 - Nociones espaciales relativas: de..."]
        MA02_OA_14["MA02 OA 14 - Representación concreta y pictóri..."]
        MA03_OA_14["MA03 OA 14 - Lectura de mapas simples y planos..."]
        MA04_OA_15["MA04 OA 15 - Localización absoluta mediante co..."]
        MA05_OA_16["MA05 OA 16 - Primer cuadrante del plano cartes..."]
        MA05_OA_18["MA05 OA 18 - Concepto de congruencia de figura..."]
        MA07_OA_14["MA07 OA 14 - Plano cartesiano completo (cuatro..."]
        MA08_OA_13["MA08 OA 13 - Traslación en el plano cartesiano..."]
        MA08_OA_14["MA08 OA 14 - Composición secuencial de traslac..."]
    end
    subgraph sub_figuras_2d_3d_y_relaciones["Figuras 2D, 3D y Relaciones"]
        MA01_OA_14["MA01 OA 14 - Figuras 3D del entorno: cubo, par..."]
        MA01_OA_15["MA01 OA 15 - Líneas rectas y líneas curvas en..."]
        MA02_OA_15["MA02 OA 15 - Elementos de figuras 2D: lados re..."]
        MA02_OA_16["MA02 OA 16 - Figuras 3D: cubos, paralelepípedo..."]
        MA03_OA_15["MA03 OA 15 - Redes (plantillas) de figuras 3D:..."]
        MA03_OA_16["MA03 OA 16 - Cuerpos 3D: cubos, paralelepípedo..."]
        MA03_OA_17["MA03 OA 17 - Reconocimiento intuitivo de trasl..."]
        MA04_OA_16["MA04 OA 16 - Vistas ortogonales de figuras 3D:..."]
        MA04_OA_18["MA04 OA 18 - Ejecución de traslaciones de figu..."]
        MA05_OA_17["MA05 OA 17 - Rectas, segmentos, aristas y cara..."]
        MA06_OA_12["MA06 OA 12 - Clasificación de triángulos según..."]
        MA06_OA_13["MA06 OA 13 - Concepto de área de superficie to..."]
        MA08_OA_12["MA08 OA 12 - Identificación de catetos e hipot..."]
    end
    subgraph sub_simetria_congruencia_e_isometrias["Simetría, Congruencia e Isometrías"]
        MA04_OA_17["MA04 OA 17 - Concepto de línea (eje) de simetr..."]
        MA06_OA_14["MA06 OA 14 - Concepto de teselado (recubrimien..."]
        MA07_OA_12["MA07 OA 12 - Construcción con regla y compás (..."]
    end

    MA01_OA_13 --> MA02_OA_14
    MA01_OA_14 --> MA02_OA_15
    MA01_OA_15 -.-> MA02_OA_15
    MA01_OA_14 --> MA02_OA_16
    MA01_OA_15 -.-> MA02_OA_16
    MA02_OA_14 --> MA03_OA_14
    MA02_OA_16 --> MA03_OA_15
    MA02_OA_15 -.-> MA03_OA_15
    MA02_OA_16 --> MA03_OA_16
    MA02_OA_15 -.-> MA03_OA_16
    MA02_OA_15 --> MA03_OA_17
    MA02_OA_14 -.-> MA03_OA_17
    MA03_OA_14 --> MA04_OA_15
    MA03_OA_16 --> MA04_OA_16
    MA03_OA_15 -.-> MA04_OA_16
    MA03_OA_17 --> MA04_OA_17
    MA02_OA_15 -.-> MA04_OA_17
    MA03_OA_17 --> MA04_OA_18
    MA04_OA_17 -.-> MA04_OA_18
    MA03_OA_14 -.-> MA04_OA_18
    MA04_OA_15 --> MA05_OA_16
    MA03_OA_16 --> MA05_OA_17
    MA04_OA_18 --> MA05_OA_18
    MA04_OA_17 -.-> MA05_OA_18
    MA05_OA_16 -.-> MA05_OA_18
    MA05_OA_17 --> MA06_OA_12
    MA03_OA_15 --> MA06_OA_13
    MA05_OA_18 --> MA06_OA_14
    MA04_OA_18 -.-> MA06_OA_14
    MA06_OA_12 --> MA07_OA_12
    MA05_OA_17 -.-> MA07_OA_12
    MA05_OA_18 -.-> MA07_OA_12
    MA05_OA_16 --> MA07_OA_14
    MA06_OA_12 --> MA08_OA_12
    MA07_OA_14 --> MA08_OA_13
    MA05_OA_18 -.-> MA08_OA_13
    MA08_OA_13 --> MA08_OA_14
    MA06_OA_14 -.-> MA08_OA_14

    class MA01_OA_13,MA01_OA_14,MA01_OA_15 fundacional
    class MA02_OA_14,MA02_OA_15,MA02_OA_16,MA03_OA_14,MA03_OA_15,MA03_OA_16,MA03_OA_17,MA04_OA_15,MA04_OA_16,MA04_OA_17,MA04_OA_18,MA05_OA_16,MA05_OA_17,MA05_OA_18,MA06_OA_12,MA06_OA_13,MA06_OA_14 oficial
    class MA07_OA_12,MA07_OA_14,MA08_OA_12,MA08_OA_13,MA08_OA_14 revision
```

### 2.5. Magnitudes y Geometría Métrica (32 OA)

Medición de tiempo, longitud, masa, ángulos, perímetros, áreas de polígonos y círculo, superficies y volúmenes de cuerpos geométricos.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_tiempo_longitud_y_masa["Tiempo, Longitud y Masa"]
        MA01_OA_16["MA01 OA 16 - Duración de eventos cotidianos"]
        MA01_OA_17["MA01 OA 17 - Secuencia temporal cotidiana (aye..."]
        MA01_OA_18["MA01 OA 18 - Atributo de longitud en objetos c..."]
        MA02_OA_17["MA02 OA 17 - Estructura del calendario: días,..."]
        MA02_OA_18["MA02 OA 18 - Lectura de relojes digitales (for..."]
        MA02_OA_19["MA02 OA 19 - Medición de longitudes con unidad..."]
        MA03_OA_19["MA03 OA 19 - Lectura e interpretación de línea..."]
        MA03_OA_20["MA03 OA 20 - Lectura y registro en relojes aná..."]
        MA03_OA_22["MA03 OA 22 - Medición de masa/peso en gramos (..."]
        MA04_OA_20["MA04 OA 20 - Notación horaria A.M. y P.M. (sis..."]
        MA04_OA_21["MA04 OA 21 - Equivalencias temporales: 1 minut..."]
        MA04_OA_22["MA04 OA 22 - Medición de longitudes en metros..."]
        MA05_OA_19["MA05 OA 19 - Medición de longitudes en metros..."]
        MA05_OA_20["MA05 OA 20 - Sistema métrico decimal de longit..."]
    end
    subgraph sub_angulos_y_poligonos["Ángulos y Polígonos"]
        MA03_OA_18["MA03 OA 18 - Concepto de ángulo como abertura..."]
        MA03_OA_21["MA03 OA 21 - Concepto de perímetro como longit..."]
        MA04_OA_19["MA04 OA 19 - Uso del transportador para medir..."]
        MA04_OA_23["MA04 OA 23 - Concepto de área como medida de s..."]
        MA05_OA_21["MA05 OA 21 - Relación e independencia entre pe..."]
        MA05_OA_22["MA05 OA 22 - Áreas de triángulos por comparaci..."]
        MA06_OA_15["MA06 OA 15 - Clasificación de ángulos según me..."]
        MA06_OA_16["MA06 OA 16 - Ángulos opuestos por el vértice e..."]
        MA06_OA_17["MA06 OA 17 - Suma de los ángulos interiores de..."]
        MA06_OA_20["MA06 OA 20 - Estimación de ángulos respecto a..."]
        MA06_OA_21["MA06 OA 21 - Ángulos entre rectas paralelas co..."]
        MA07_OA_10["MA07 OA 10 - Suma de ángulos interiores de un..."]
    end
    subgraph sub_perimetro_area_y_volumen["Perímetro, Área y Volumen"]
        MA04_OA_24["MA04 OA 24 - Concepto de volumen como espacio..."]
        MA06_OA_18["MA06 OA 18 - Área de la superficie total de cu..."]
        MA06_OA_19["MA06 OA 19 - Volumen de cubos (a × a × a = a³)"]
        MA07_OA_11["MA07 OA 11 - Elementos del círculo y la circun..."]
        MA07_OA_13["MA07 OA 13 - Fórmula del área del triángulo: A..."]
        MA08_OA_11["MA08 OA 11 - Área de superficie de prismas rec..."]
    end

    subgraph sub_puente_externo["Puentes desde otras Familias"]
        MA02_OA_15["MA02 OA 15 - Espacio, Formas y Transformaciones"]
    end

    MA01_OA_17 --> MA02_OA_17
    MA01_OA_16 --> MA02_OA_18
    MA01_OA_18 --> MA02_OA_19
    MA02_OA_15 -.-> MA03_OA_18
    MA02_OA_17 --> MA03_OA_19
    MA02_OA_18 --> MA03_OA_20
    MA02_OA_19 --> MA03_OA_21
    MA02_OA_19 --> MA03_OA_22
    MA03_OA_18 --> MA04_OA_19
    MA03_OA_20 --> MA04_OA_20
    MA03_OA_20 --> MA04_OA_21
    MA04_OA_20 -.-> MA04_OA_21
    MA02_OA_19 --> MA04_OA_22
    MA03_OA_21 --> MA04_OA_23
    MA04_OA_23 --> MA04_OA_24
    MA04_OA_22 --> MA05_OA_19
    MA04_OA_22 --> MA05_OA_20
    MA05_OA_19 -.-> MA05_OA_20
    MA04_OA_23 --> MA05_OA_21
    MA03_OA_21 -.-> MA05_OA_21
    MA04_OA_23 --> MA05_OA_22
    MA05_OA_21 -.-> MA05_OA_22
    MA04_OA_19 --> MA06_OA_15
    MA06_OA_15 --> MA06_OA_16
    MA06_OA_15 --> MA06_OA_17
    MA04_OA_23 --> MA06_OA_18
    MA04_OA_24 --> MA06_OA_19
    MA04_OA_19 --> MA06_OA_20
    MA06_OA_16 --> MA06_OA_21
    MA06_OA_17 -.-> MA06_OA_21
    MA06_OA_17 --> MA07_OA_10
    MA06_OA_21 -.-> MA07_OA_10
    MA05_OA_22 --> MA07_OA_11
    MA05_OA_22 --> MA07_OA_13
    MA06_OA_19 --> MA08_OA_11
    MA06_OA_18 -.-> MA08_OA_11
    MA07_OA_11 -.-> MA08_OA_11
    MA07_OA_13 -.-> MA08_OA_11

    class MA01_OA_16,MA01_OA_17,MA01_OA_18 fundacional
    class MA02_OA_17,MA02_OA_18,MA02_OA_19,MA03_OA_18,MA03_OA_19,MA03_OA_20,MA03_OA_21,MA03_OA_22,MA04_OA_19,MA04_OA_20,MA04_OA_21,MA04_OA_22,MA04_OA_23,MA04_OA_24,MA05_OA_19,MA05_OA_20,MA05_OA_21,MA05_OA_22,MA06_OA_15,MA06_OA_16,MA06_OA_17,MA06_OA_18,MA06_OA_19,MA06_OA_20,MA06_OA_21 oficial
    class MA07_OA_10,MA07_OA_11,MA07_OA_13,MA08_OA_11 revision
    class MA02_OA_15 externa
```

### 2.6. Datos, Estadística y Probabilidad (28 OA)

Recolección y representación gráfica de datos, medidas de tendencia central y posición, análisis crítico e incertidumbre/probabilidad.

```mermaid
flowchart LR
    classDef fundacional fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef oficial fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1e3a8a
    classDef revision fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,stroke-dasharray: 5 3,color:#78350f
    classDef externa fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 3 3,color:#374151

    subgraph sub_recoleccion_y_representacion_datos["Recolección y Representación de Datos"]
        MA01_OA_19["MA01 OA 19 - Recolección de datos cotidianos m..."]
        MA01_OA_20["MA01 OA 20 - Pictogramas con escala 1:1 (cada..."]
        MA02_OA_20["MA02 OA 20 - Preguntas estadísticas sobre jueg..."]
        MA02_OA_22["MA02 OA 22 - Pictogramas con escala (cada símb..."]
        MA03_OA_23["MA03 OA 23 - Diseño y aplicación de encuestas..."]
        MA03_OA_25["MA03 OA 25 - Pictogramas con escala (incluyend..."]
        MA03_OA_26["MA03 OA 26 - Diagramas de puntos sobre una rec..."]
        MA04_OA_27["MA04 OA 27 - Lectura crítica de pictogramas y..."]
        MA05_OA_26["MA05 OA 26 - Tablas de datos incompletas y su..."]
        MA06_OA_24["MA06 OA 24 - Gráficos de barra doble (leyenda..."]
    end
    subgraph sub_medidas_estadisticas_y_analisis["Medidas Estadísticas y Análisis"]
        MA05_OA_23["MA05 OA 23 - Promedio o media aritmética de un..."]
        MA07_OA_15["MA07 OA 15 - Población y muestra representativa"]
        MA07_OA_16["MA07 OA 16 - Tablas de frecuencias absolutas y..."]
        MA07_OA_17["MA07 OA 17 - Interpretación comparativa de med..."]
        MA08_OA_15["MA08 OA 15 - Medidas de posición: percentiles..."]
        MA08_OA_16["MA08 OA 16 - Comparación de distintos tipos de..."]
    end
    subgraph sub_aleatoriedad_probabilidad_y_combinatoria["Aleatoriedad, Probabilidad y Combinatoria"]
        MA02_OA_21["MA02 OA 21 - Experimentos aleatorios simples c..."]
        MA03_OA_24["MA03 OA 24 - Registro y ordenamiento creciente..."]
        MA04_OA_25["MA04 OA 25 - Diseño y análisis de encuestas"]
        MA04_OA_26["MA04 OA 26 - Experimentos aleatorios lúdicos y..."]
        MA05_OA_24["MA05 OA 24 - Lenguaje cualitativo de la probab..."]
        MA05_OA_25["MA05 OA 25 - Comparación cualitativa de probab..."]
        MA05_OA_27["MA05 OA 27 - Estructura del diagrama de tallo..."]
        MA06_OA_22["MA06 OA 22 - Comparación de distribuciones de..."]
        MA06_OA_23["MA06 OA 23 - Repetición de un mismo experiment..."]
        MA07_OA_18["MA07 OA 18 - Probabilidad experimental estimad..."]
        MA07_OA_19["MA07 OA 19 - Probabilidad teórica (Regla de La..."]
        MA08_OA_17["MA08 OA 17 - Principio combinatorio multiplica..."]
    end

    subgraph sub_puente_externo["Puentes desde otras Familias"]
        MA04_OA_06["MA04 OA 06 - Sentido Numérico y Operaciones"]
        MA06_OA_04["MA06 OA 04 - Racionales, Proporcionalidad y Potencias"]
    end

    MA01_OA_19 --> MA01_OA_20
    MA01_OA_19 --> MA02_OA_20
    MA02_OA_20 --> MA02_OA_21
    MA01_OA_20 --> MA02_OA_22
    MA02_OA_20 --> MA03_OA_23
    MA02_OA_22 -.-> MA03_OA_23
    MA02_OA_21 --> MA03_OA_24
    MA02_OA_22 --> MA03_OA_25
    MA03_OA_23 -.-> MA03_OA_25
    MA02_OA_22 --> MA03_OA_26
    MA03_OA_23 -.-> MA03_OA_26
    MA03_OA_23 --> MA04_OA_25
    MA03_OA_25 -.-> MA04_OA_25
    MA03_OA_24 --> MA04_OA_26
    MA03_OA_25 --> MA04_OA_27
    MA04_OA_06 -.-> MA05_OA_23
    MA03_OA_24 -.-> MA05_OA_23
    MA04_OA_26 --> MA05_OA_24
    MA05_OA_24 --> MA05_OA_25
    MA04_OA_27 --> MA05_OA_26
    MA03_OA_26 --> MA05_OA_27
    MA04_OA_25 -.-> MA05_OA_27
    MA05_OA_27 --> MA06_OA_22
    MA03_OA_26 -.-> MA06_OA_22
    MA05_OA_25 --> MA06_OA_23
    MA05_OA_26 --> MA06_OA_24
    MA06_OA_04 -.-> MA07_OA_15
    MA06_OA_24 -.-> MA07_OA_15
    MA05_OA_23 --> MA07_OA_16
    MA06_OA_24 -.-> MA07_OA_16
    MA07_OA_16 --> MA07_OA_17
    MA06_OA_23 --> MA07_OA_18
    MA07_OA_18 --> MA07_OA_19
    MA07_OA_17 --> MA08_OA_15
    MA07_OA_16 -.-> MA08_OA_15
    MA06_OA_24 --> MA08_OA_16
    MA08_OA_15 -.-> MA08_OA_16
    MA07_OA_19 --> MA08_OA_17

    class MA01_OA_19 fundacional
    class MA01_OA_20,MA02_OA_20,MA02_OA_21,MA02_OA_22,MA03_OA_23,MA03_OA_24,MA03_OA_25,MA03_OA_26,MA04_OA_25,MA04_OA_26,MA04_OA_27,MA05_OA_23,MA05_OA_24,MA05_OA_25,MA05_OA_26,MA05_OA_27,MA06_OA_22,MA06_OA_23,MA06_OA_24 oficial
    class MA07_OA_15,MA07_OA_16,MA07_OA_17,MA07_OA_18,MA07_OA_19,MA08_OA_15,MA08_OA_16,MA08_OA_17 revision
    class MA04_OA_06,MA06_OA_04 externa
```

---

## 3. Conexiones Transversales entre las 6 Familias Diagnósticas

El siguiente diagrama resume las conexiones transversales declaradas entre distintas Familias
Diagnósticas en el Mapa de Progresión Curricular SIGRA (287 conexiones transversales en total).
Las flechas muestran la dirección de apoyo curricular entre familias junto con el número de enlaces.

```mermaid
flowchart LR
    classDef familia fill:#eef2ff,stroke:#4f46e5,stroke-width:2px,color:#1e1b4b

    F1["Sentido Numérico y Operaciones (Naturales y Enteros) (48 OA)"]
    F2["Racionales, Proporcionalidad y Potencias (27 OA)"]
    F3["Patrones, Álgebra y Funciones (22 OA)"]
    F4["Espacio, Formas y Transformaciones (25 OA)"]
    F5["Magnitudes y Geometría Métrica (32 OA)"]
    F6["Datos, Estadística y Probabilidad (28 OA)"]

    F4 -->|"32 enlaces"| F5
    F3 -->|"28 enlaces"| F1
    F1 -->|"27 enlaces"| F3
    F5 -->|"26 enlaces"| F1
    F6 -->|"24 enlaces"| F1
    F6 -->|"20 enlaces"| F2
    F2 -->|"19 enlaces"| F1
    F5 -->|"16 enlaces"| F4
    F2 -->|"11 enlaces"| F5
    F1 -->|"11 enlaces"| F5
    F2 -->|"8 enlaces"| F3
    F1 -->|"8 enlaces"| F6
    F2 -->|"7 enlaces"| F6
    F1 -->|"7 enlaces"| F2
    F4 -->|"6 enlaces"| F1
    F5 -->|"6 enlaces"| F3
    F5 -->|"6 enlaces"| F2
    F3 -->|"6 enlaces"| F2
    F4 -->|"5 enlaces"| F3
    F3 -->|"5 enlaces"| F4
    F4 -->|"3 enlaces"| F2
    F3 -->|"3 enlaces"| F5
    F3 -->|"1 enlace"| F6
    F2 -->|"1 enlace"| F4

    class F1,F2,F3,F4,F5,F6 familia
```

### Matriz Resumen de Conexiones Transversales

| Familia Origen | Familia Destino | N.º Conexiones |
| :--- | :--- | :---: |
| Espacio, Formas y Transformaciones | Magnitudes y Geometría Métrica | 32 |
| Patrones, Álgebra y Funciones | Sentido Numérico y Operaciones (Naturales y Enteros) | 28 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | Patrones, Álgebra y Funciones | 27 |
| Magnitudes y Geometría Métrica | Sentido Numérico y Operaciones (Naturales y Enteros) | 26 |
| Datos, Estadística y Probabilidad | Sentido Numérico y Operaciones (Naturales y Enteros) | 24 |
| Datos, Estadística y Probabilidad | Racionales, Proporcionalidad y Potencias | 20 |
| Racionales, Proporcionalidad y Potencias | Sentido Numérico y Operaciones (Naturales y Enteros) | 19 |
| Magnitudes y Geometría Métrica | Espacio, Formas y Transformaciones | 16 |
| Racionales, Proporcionalidad y Potencias | Magnitudes y Geometría Métrica | 11 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | Magnitudes y Geometría Métrica | 11 |
| Racionales, Proporcionalidad y Potencias | Patrones, Álgebra y Funciones | 8 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | Datos, Estadística y Probabilidad | 8 |
| Racionales, Proporcionalidad y Potencias | Datos, Estadística y Probabilidad | 7 |
| Sentido Numérico y Operaciones (Naturales y Enteros) | Racionales, Proporcionalidad y Potencias | 7 |
| Espacio, Formas y Transformaciones | Sentido Numérico y Operaciones (Naturales y Enteros) | 6 |
| Magnitudes y Geometría Métrica | Patrones, Álgebra y Funciones | 6 |
| Magnitudes y Geometría Métrica | Racionales, Proporcionalidad y Potencias | 6 |
| Patrones, Álgebra y Funciones | Racionales, Proporcionalidad y Potencias | 6 |
| Espacio, Formas y Transformaciones | Patrones, Álgebra y Funciones | 5 |
| Patrones, Álgebra y Funciones | Espacio, Formas y Transformaciones | 5 |
| Espacio, Formas y Transformaciones | Racionales, Proporcionalidad y Potencias | 3 |
| Patrones, Álgebra y Funciones | Magnitudes y Geometría Métrica | 3 |
| Patrones, Álgebra y Funciones | Datos, Estadística y Probabilidad | 1 |
| Racionales, Proporcionalidad y Potencias | Espacio, Formas y Transformaciones | 1 |

