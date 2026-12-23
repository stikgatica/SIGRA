"""Catálogo de ampliación de apoyos pedagógicos inclusivos — Fase 1.4 (96 preguntas).

Prioriza las familias diagnósticas y cursos con menor cobertura real
(Sentido Numérico, Magnitudes, Datos, Racionales, Espacio y Patrones; foco en
3.º a 6.º básico) en cuatro sublotes de 24 preguntas (Sublotes 4.1 a 4.4).
"""

from __future__ import annotations

APOYOS_FASE_14: dict[str, dict] = {
    # =========================================================================
    # SUBLOTE 4.1 (18 implementados + 6 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA04-03-A": {
        "pregunta_id": "P-MA04-03-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Alineación posicional para restar 504 - 268",
        "orientacion": (
            "Comienza por las unidades (U). Como las decenas tienen 0, recuerda "
            "canjear desde las centenas hacia las decenas y luego a las unidades."
        ),
        "fundamentacion_pedagogica": (
            "Organizar minuendo y sustraendo en columnas C-D-U apoya el canje "
            "a través del cero sin ejecutar la sustracción."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["5", "0", "4"],
                ["2", "6", "8"],
            ],
        },
    },
    "P-MA04-05-A": {
        "pregunta_id": "P-MA04-05-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Descomposición posicional para 124 × 3",
        "orientacion": (
            "Multiplica por 3 cada parte de 124 (centenas, decenas y unidades) "
            "y luego suma los productos parciales."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 124 en 100 + 20 + 4 apoya la multiplicación por un "
            "dígito con comprensión del valor posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Descomposición de 124", "Multiplicar por 3", "Producto parcial"],
            "filas": [
                ["100", "100 × 3", "?"],
                ["20", "20 × 3", "?"],
                ["4", "4 × 3", "?"],
            ],
        },
    },
    "P-MA04-07-A": {
        "pregunta_id": "P-MA04-07-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Organización de pasos: compra y vuelto",
        "orientacion": (
            "Calcula primero el costo total de los 3 cuadernos y luego réstalo "
            "al billete de $2 000 para obtener el vuelto."
        ),
        "fundamentacion_pedagogica": (
            "Separar los dos pasos del problema rutinario de dinero apoya la "
            "planificación sin realizar las operaciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Paso", "Datos del enunciado", "Monto ($)"],
            "filas": [
                ["1. Costo de 3 cuadernos", "3 × $450", "?"],
                ["2. Pago con billete", "$2 000", "$2 000"],
                ["3. Vuelto recibido", "$2 000 - costo", "?"],
            ],
        },
    },
    "P-MA05-03-A": {
        "pregunta_id": "P-MA05-03-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Cuadrícula de productos parciales: 34 × 26",
        "orientacion": (
            "Multiplica cada fila (30 y 4) por cada columna (20 y 6) y suma "
            "los cuatro productos parciales."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de doble entrada (modelo de área) estructura la "
            "multiplicación de 2 por 2 dígitos sin calcular los resultados."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "doble_entrada",
            "titulo_filas": "34 = 30 + 4",
            "titulo_columnas": "26 = 20 + 6",
            "filas": ["30", "4"],
            "columnas": ["20", "6"],
            "texto_celda": "?",
        },
    },
    "P-MA05-04-A": {
        "pregunta_id": "P-MA05-04-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Descomposición para dividir 618 ÷ 6",
        "orientacion": (
            "Separa 618 en 600 y 18, divide cada parte por 6 y luego suma "
            "ambos cocientes (cuida el cero en las decenas)."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 618 en múltiplos directos de 6 ayuda a prevenir el "
            "error frecuente de omitir el 0 intermedio en el cociente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Parte de 618", "División por 6", "Cociente parcial"],
            "filas": [
                ["600", "600 ÷ 6", "?"],
                ["18", "18 ÷ 6", "?"],
            ],
        },
    },
    "P-MA04-19-A": {
        "pregunta_id": "P-MA04-19-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Referencia de ángulo recto (90°)",
        "orientacion": (
            "Compara un ángulo más cerrado que 90° con las dos marcas del "
            "transportador (60 y 120) para elegir la escala correcta."
        ),
        "fundamentacion_pedagogica": (
            "Contrastar visualmente un ángulo agudo respecto del ángulo recto "
            "de 90° ayuda a decidir entre la escala interior y exterior del transportador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "angulo_complementario",
            "angulo_conocido": "< 90°",
            "angulo_incognita": "90°",
        },
    },
    "P-MA04-20-A": {
        "pregunta_id": "P-MA04-20-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Equivalencia de formato 12 h a 24 h",
        "orientacion": (
            "Después del mediodía (P.M.), suma 12 horas a la hora indicada "
            "manteniendo los mismos minutos."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar horas de referencia P.M. consecutivas facilita la "
            "conversión al formato de 24 horas sin escribir la respuesta."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Formato 12 horas", "Formato 24 horas"],
            "filas": [
                ["12:00 P.M.", "12:00"],
                ["1:00 P.M.", "13:00"],
                ["2:00 P.M.", "14:00"],
                ["4:30 P.M.", "?"],
            ],
        },
    },
    "P-MA06-20-A": {
        "pregunta_id": "P-MA06-20-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Escala del transportador entre 25° y 105°",
        "orientacion": (
            "Calcula la diferencia entre la marca mayor (105°) y la marca "
            "menor (25°) sobre la misma escala del transportador."
        ),
        "fundamentacion_pedagogica": (
            "Representar las dos lecturas sobre una escala lineal concreta "
            "la medición de ángulos cuando el primer rayo no parte en 0°."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 20,
            "max": 110,
            "paso_marcas": 10,
            "marcas_etiquetadas": [20, 30, 50, 70, 90, 110],
            "marcas_ocultas": [],
            "saltos": [
                {"desde": 25, "hasta": 105, "etiqueta": "25° a 105° (?)"},
            ],
        },
    },
    "P-MA04-25-A": {
        "pregunta_id": "P-MA04-25-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación de encuestas de 40 estudiantes",
        "orientacion": (
            "Completa primero cuántos estudiantes prefieren Básquetbol en 4.º "
            "básico (de un total de 40) y luego compáralo con la muestra del colegio."
        ),
        "fundamentacion_pedagogica": (
            "Organizar ambas encuestas en una tabla paralela evita confundir "
            "los datos de Fútbol con los de Básquetbol."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Grupo", "Fútbol", "Básquetbol", "Total"],
            "filas": [
                ["4.º básico", "26", "?", "40"],
                ["Muestra colegio", "19", "21", "40"],
            ],
        },
    },
    "P-MA05-27-A": {
        "pregunta_id": "P-MA05-27-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Diagrama de tallo y hojas de edades",
        "orientacion": (
            "Cada dígito en la columna Hojas corresponde a un dato individual. "
            "Cuenta todas las hojas del diagrama."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el diagrama en formato tabular Tallo | Hojas evita "
            "contar los tallos en lugar de los datos individuales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Tallo", "Hojas"],
            "filas": [
                ["1", "4, 7"],
                ["2", "0, 3, 5"],
                ["3", "1"],
            ],
            "leyenda": "Clave: 2 | 3 = 23 años",
        },
    },
    "P-MA03-23-A": {
        "pregunta_id": "P-MA03-23-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Respuestas registradas en la encuesta",
        "orientacion": (
            "Revisa cada tarjeta de respuesta una por una y cuenta cuántas "
            "veces aparece Pera."
        ),
        "fundamentacion_pedagogica": (
            "Separar las respuestas textuales en tarjetas visuales ordenadas "
            "reduce errores de omisión al determinar frecuencias."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Pera", "Manzana", "Pera", "Uva", "Manzana", "Pera", "Uva", "Pera"],
            "mostrar_arcos": False,
        },
    },
    "P-MA03-24-A": {
        "pregunta_id": "P-MA03-24-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Recta para hallar el punto medio",
        "orientacion": (
            "Ubica el menor resultado (4) y el mayor resultado (10) en la recta "
            "para identificar el número que queda exactamente al medio."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica concretiza la idea de punto medio como equidistancia "
            "entre el mínimo y el máximo del conjunto."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 3,
            "max": 11,
            "paso_marcas": 1,
            "marcas_etiquetadas": [3, 4, 5, 6, 8, 9, 10, 11],
            "marcas_ocultas": [7],
            "saltos": [
                {"desde": 4, "hasta": 10, "etiqueta": "Menor (4) a Mayor (10)"},
            ],
        },
    },
    "P-MA06-07-A": {
        "pregunta_id": "P-MA06-07-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Multiplicación de décimos: 0,4 × 0,2",
        "orientacion": (
            "Observa ambos factores expresados como décimos. Al multiplicar "
            "décimos por décimos el resultado corresponde a centésimos."
        ),
        "fundamentacion_pedagogica": (
            "Relacionar 0,4 y 0,2 con sus fracciones decimales ayuda a ubicar "
            "correctamente la coma y evitar responder 0,8."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Factor decimal", "Como fracción decimal"],
            "filas": [
                ["0,4", "4/10"],
                ["0,2", "2/10"],
            ],
            "leyenda": "Recuerda: décimos × décimos = centésimos (dos cifras decimales).",
        },
    },
    "P-MA04-09-B": {
        "pregunta_id": "P-MA04-09-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Sustracción de fracciones con igual denominador",
        "orientacion": (
            "Compara 5/6 arriba con 2/6 abajo: al quitar 2 sextos a 5 sextos, "
            "cuenta cuántos sextos quedan."
        ),
        "fundamentacion_pedagogica": (
            "Alinear dos barras divididas en sextos apoya la sustracción de "
            "fracciones homogéneas manteniendo el denominador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "5/6", "partes_totales": 6, "partes_pintadas": 5, "color": "#2563eb"},
                {"etiqueta": "Quitar 2/6", "partes_totales": 6, "partes_pintadas": 2, "color": "#dc2626"},
            ],
        },
    },
    "P-MA04-10-B": {
        "pregunta_id": "P-MA04-10-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Representación del número mixto 2 3/4",
        "orientacion": (
            "Observa cuántas barras están pintadas completamente (enteros "
            "completos) y cuál está pintada solo en parte."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar las barras completas separadas de la fracción propia "
            "concretiza la estructura de un número mixto."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Barra 1", "partes_totales": 4, "partes_pintadas": 4, "color": "#2563eb"},
                {"etiqueta": "Barra 2", "partes_totales": 4, "partes_pintadas": 4, "color": "#2563eb"},
                {"etiqueta": "Barra 3 (3/4)", "partes_totales": 4, "partes_pintadas": 3, "color": "#059669"},
            ],
        },
    },
    "P-MA05-18-A": {
        "pregunta_id": "P-MA05-18-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo de lados 3 cm, 4 cm y 5 cm",
        "orientacion": (
            "Observa las medidas del triángulo original y recuerda qué ocurre "
            "con el tamaño de los lados cuando una figura solo se rota."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar las tres medidas sobre el triángulo apoya identificar el "
            "lado mayor y vincular la rotación con la congruencia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_lados",
            "lado_izq": "3 cm",
            "lado_der": "4 cm",
            "base": "5 cm",
        },
    },
    "P-MA08-09-A": {
        "pregunta_id": "P-MA08-09-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Comparación para la inecuación 0,5x + 3 < 7",
        "orientacion": (
            "El lado izquierdo (0,5x + 3) es menor que 7. Despeja x aplicando "
            "las mismas operaciones en ambos lados."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar los dos miembros de la inecuación ordena el despeje "
            "en dos pasos manteniendo el sentido de la desigualdad."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "comparacion_neutra",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "0,5x + 3", "etiqueta": "Menor que 7 (<)"},
            "derecho": {"tipo": "bloque_constante", "valor": "7", "etiqueta": "7"},
        },
    },
    "P-MA04-14-B": {
        "pregunta_id": "P-MA04-14-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para △ - 6 = 10",
        "orientacion": (
            "Ambos platillos tienen el mismo valor. Aplica la operación inversa "
            "de restar 6 para hallar el valor de △."
        ),
        "fundamentacion_pedagogica": (
            "La representación en equilibrio refuerza la operación inversa al "
            "resolver ecuaciones sustractivas en 4.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "△ - 6", "etiqueta": "△ - 6"},
            "derecho": {"tipo": "bloque_constante", "valor": "10", "etiqueta": "10"},
        },
    },
    # =========================================================================
    # SUBLOTE 4.2 (20 implementados + 4 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA05-06-A": {
        "pregunta_id": "P-MA05-06-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Organización de pasos: compra de pelotas",
        "orientacion": (
            "Calcula primero el costo total de las 12 pelotas y luego réstalo "
            "al dinero reunido ($18 000) para saber cuánto sobra."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar los dos pasos en tabla apoya la resolución de problemas "
            "combinados con dinero sin realizar los cálculos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Paso", "Cálculo", "Monto ($)"],
            "filas": [
                ["1. Costo 12 pelotas", "12 × $1 200", "?"],
                ["2. Dinero reunido", "Dato inicial", "$18 000"],
                ["3. Dinero que sobra", "$18 000 - costo", "?"],
            ],
        },
    },
    "P-MA03-03-A": {
        "pregunta_id": "P-MA03-03-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación posicional de 495, 502 y 459",
        "orientacion": (
            "Compara los tres números de izquierda a derecha, comenzando por "
            "la columna de las Centenas (C)."
        ),
        "fundamentacion_pedagogica": (
            "Alinear las cifras en columnas C-D-U facilita comparar números de "
            "tres dígitos sin señalar cuál es el mayor."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["4", "9", "5"],
                ["5", "0", "2"],
                ["4", "5", "9"],
            ],
        },
    },
    "P-MA03-07-A": {
        "pregunta_id": "P-MA03-07-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Familia de operaciones: ? - 150 = 230",
        "orientacion": (
            "Usa la operación inversa de la resta (la suma) para hallar el "
            "número inicial al que se le quitaron 150."
        ),
        "fundamentacion_pedagogica": (
            "Representar la igualdad en equilibrio conecta la familia de "
            "operaciones aditivas con la búsqueda del minuendo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "? - 150", "etiqueta": "? - 150"},
            "derecho": {"tipo": "bloque_constante", "valor": "230", "etiqueta": "230"},
        },
    },
    "P-MA03-10-A": {
        "pregunta_id": "P-MA03-10-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Cálculo de vuelto desde $320 hasta $500",
        "orientacion": (
            "Calcula cuánto falta avanzar desde $320 hasta llegar a $500 para "
            "determinar el vuelto."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el vuelto como distancia en la recta desde 320 hasta 500 "
            "apoya tanto el conteo ascendente como la sustracción."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 300,
            "max": 520,
            "paso_marcas": 20,
            "marcas_etiquetadas": [300, 320, 400, 500],
            "marcas_ocultas": [],
            "saltos": [
                {"desde": 320, "hasta": 500, "etiqueta": "Vuelto (?)"},
            ],
        },
    },
    "P-MA06-02-A": {
        "pregunta_id": "P-MA06-02-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Plan de pago en cuotas de la bicicleta",
        "orientacion": (
            "Resta primero el pie ($30 000) al precio total ($120 000) y luego "
            "divide el saldo en 6 cuotas iguales."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar los dos pasos del problema financiero evita dividir "
            "el precio total sin descontar antes el pie."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Paso", "Operación", "Monto ($)"],
            "filas": [
                ["1. Saldo por pagar", "$120 000 - $30 000", "?"],
                ["2. Valor de cada cuota", "Saldo ÷ 6", "?"],
            ],
        },
    },
    "P-MA02-03-A": {
        "pregunta_id": "P-MA02-03-A",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Comparación en decenas y unidades: 49 y 52",
        "orientacion": (
            "Compara primero la cantidad de barras de decena de Lucas (49) y "
            "de Sofía (52) para saber cuál es mayor."
        ),
        "fundamentacion_pedagogica": (
            "Representar 49 y 52 con bloques multibase muestra visualmente por "
            "qué 5 decenas superan a 4 decenas y 9 unidades."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Lucas ($49)", "decenas": 4, "unidades": 9, "color": "#2563eb"},
                {"etiqueta": "Sofía ($52)", "decenas": 5, "unidades": 2, "color": "#059669"},
            ],
        },
    },
    "P-MA02-18-A": {
        "pregunta_id": "P-MA02-18-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Reloj análogo marcando las 10 y media",
        "orientacion": (
            "Observa la hora (10) y recuerda cuántos minutos corresponden a "
            "media hora (cuando el minutero apunta al 6)."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el reloj análogo apoya la relación entre 'y media' y "
            "30 minutos en la escritura digital."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "reloj_analogo",
            "hora": 10,
            "minutos": 30,
        },
    },
    "P-MA04-19-B": {
        "pregunta_id": "P-MA04-19-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación de medidas de tres ángulos",
        "orientacion": (
            "Compara las medidas en grados de los ángulos A, B y C para "
            "identificar cuál tiene la mayor abertura."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los tres ángulos en tabla facilita comparar sus "
            "magnitudes numéricas directamente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Ángulo", "Medida"],
            "filas": [
                ["A", "115°"],
                ["B", "85°"],
                ["C", "140°"],
            ],
        },
    },
    "P-MA04-20-B": {
        "pregunta_id": "P-MA04-20-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de formato 24 h a 12 h",
        "orientacion": (
            "Para horas mayores que 12:00, resta 12 a la hora y agrega P.M. "
            "conservando los minutos."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de referencia vespertina facilita convertir 19:15 al "
            "formato de 12 horas sin revelar el resultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Formato 24 horas", "Formato 12 horas"],
            "filas": [
                ["12:00", "12:00 P.M."],
                ["18:00", "6:00 P.M."],
                ["19:15", "?"],
            ],
        },
    },
    "P-MA04-21-B": {
        "pregunta_id": "P-MA04-21-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de minutos a segundos",
        "orientacion": (
            "Usa la equivalencia 1 minuto = 60 segundos para hallar cuántos "
            "segundos corresponden a 2 minutos."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la relación base 1 min = 60 s en tabla refuerza el "
            "sistema sexagesimal del tiempo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Minutos", "Segundos"],
            "filas": [
                ["1 minuto", "60 segundos"],
                ["2 minutos", "? segundos"],
            ],
        },
    },
    "P-MA04-22-B": {
        "pregunta_id": "P-MA04-22-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de centímetros a metros",
        "orientacion": (
            "Recuerda que cada 100 centímetros equivalen a 1 metro. Observa "
            "cuántos grupos de 100 cm hay en 300 cm."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de equivalencias apoya la conversión inversa cm → m "
            "sin ejecutar la división."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centímetros (cm)", "Metros (m)"],
            "filas": [
                ["100 cm", "1 m"],
                ["200 cm", "2 m"],
                ["300 cm", "? m"],
            ],
        },
    },
    "P-MA06-23-A": {
        "pregunta_id": "P-MA06-23-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Probabilidad esperada en 200 lanzamientos",
        "orientacion": (
            "Una moneda equilibrada tiene 2 resultados igual de probables "
            "(Cara y Sello). Observa la mitad del total de 200 lanzamientos."
        ),
        "fundamentacion_pedagogica": (
            "Asociar la probabilidad 1/2 con una barra dividida en 2 mitades "
            "iguales de 200 concretiza la frecuencia esperada."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 2,
            "partes_pintadas": 1,
            "color": "#2563eb",
            "leyenda": "Total = 200 lanzamientos · 1 de 2 resultados es Cara",
        },
    },
    "P-MA07-18-A": {
        "pregunta_id": "P-MA07-18-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Frecuencia experimental de la tapa",
        "orientacion": (
            "Divide la frecuencia de caer boca arriba (12) por el total de "
            "lanzamientos (40) y exprésalo como porcentaje."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar los resultados en una tabla con el total de 40 "
            "organiza el cálculo de frecuencia relativa porcentual."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Resultado", "Frecuencia absoluta"],
            "filas": [
                ["Boca arriba", "12"],
                ["Boca abajo", "28"],
                ["Total lanzamientos", "40"],
            ],
        },
    },
    "P-MA04-11-B": {
        "pregunta_id": "P-MA04-11-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación decimal: 0,4 y 0,25",
        "orientacion": (
            "Compara primero la columna de los décimos (d) después de la coma "
            "para saber qué decimal es mayor."
        ),
        "fundamentacion_pedagogica": (
            "Alinear 0,40 y 0,25 en tabla posicional ayuda a superar la "
            "confusión de comparar 4 con 25 como si fueran enteros."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Número", "U", ",", "d", "c"],
            "filas": [
                ["0,4", "0", ",", "4", "0"],
                ["0,25", "0", ",", "2", "5"],
            ],
        },
    },
    "P-MA04-12-B": {
        "pregunta_id": "P-MA04-12-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Sustracción decimal alineada: 2,5 - 1,35",
        "orientacion": (
            "Alinea las comas decimales completando el cero en los centésimos "
            "(2,50 - 1,35) antes de restar."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar 2,50 y 1,35 alineados por la coma previene el error de "
            "bajar el 5 sin realizar el canje desde los décimos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Unidades", ",", "Décimos", "Centésimos"],
            "filas": [
                ["2", ",", "5", "0"],
                ["1", ",", "3", "5"],
            ],
        },
    },
    "P-MA05-07-B": {
        "pregunta_id": "P-MA05-07-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Simplificación de 6/8 agrupando de a 2",
        "orientacion": (
            "Compara la barra de 6/8 arriba con la barra de abajo dividida en "
            "4 partes iguales para ver cuántas partes coinciden."
        ),
        "fundamentacion_pedagogica": (
            "Alinear octavos y cuartos hace visible por qué dividir numerador "
            "y denominador por 2 conserva la misma fracción del entero."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "6/8", "partes_totales": 8, "partes_pintadas": 6, "color": "#2563eb"},
                {"etiqueta": "Entero en 4 partes", "partes_totales": 4, "partes_pintadas": 0, "color": "#94a3b8"},
            ],
        },
    },
    "P-MA03-17-A": {
        "pregunta_id": "P-MA03-17-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Movimiento de manecillas alrededor del centro",
        "orientacion": (
            "Observa cómo las manecillas giran manteniendo fijo el punto "
            "central del reloj."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el reloj con su centro destacado apoya identificar el "
            "tipo de transformación isométrica sin nombrarla."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "reloj_analogo",
            "hora": 3,
            "minutos": 0,
        },
    },
    "P-MA04-17-B": {
        "pregunta_id": "P-MA04-17-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuadrado para explorar ejes de simetría",
        "orientacion": (
            "Imagina de cuántas formas distintas puedes doblar este cuadrado "
            "por la mitad (horizontal, vertical y diagonales) para que coincida."
        ),
        "fundamentacion_pedagogica": (
            "Presentar el cuadrado limpio sin líneas trazadas brinda soporte "
            "visual sin contar los ejes por el estudiante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cuadrado",
            "lado": "lados iguales",
        },
    },
    "P-MA05-14-B": {
        "pregunta_id": "P-MA05-14-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de sucesión (posición × 3 + 1)",
        "orientacion": (
            "Verifica la regla en las posiciones 1 a 4 y aplícala para "
            "encontrar el término de la posición 8."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los pares conocidos junto a la fila 8 → ? facilita "
            "evaluar la regla general de la sucesión."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Posición",
            "encabezado_salida": "Valor",
            "filas": [
                ["1", "4"],
                ["2", "7"],
                ["3", "10"],
                ["4", "13"],
                ["8", "?"],
            ],
        },
    },
    "P-MA05-15-B": {
        "pregunta_id": "P-MA05-15-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para x - 9 = 15",
        "orientacion": (
            "Si al quitar 9 a la cantidad inicial x quedan 15, usa la "
            "operación inversa para hallar cuántos stickers había al inicio."
        ),
        "fundamentacion_pedagogica": (
            "Representar x - 9 = 15 en equilibrio vincula el enunciado verbal "
            "con la ecuación y su resolución por operación inversa."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "x - 9", "etiqueta": "x - 9"},
            "derecho": {"tipo": "bloque_constante", "valor": "15", "etiqueta": "15"},
        },
    },
    # =========================================================================
    # SUBLOTE 4.3 (21 implementados + 3 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA02-04-A": {
        "pregunta_id": "P-MA02-04-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Estimación con referente de mitad (20 botones)",
        "orientacion": (
            "La barra representa el frasco completo dividido en dos mitades "
            "iguales. Si una mitad tiene 20 botones, estima el frasco completo."
        ),
        "fundamentacion_pedagogica": (
            "Representar el frasco en dos mitades iguales concretiza la "
            "estrategia de estimación usando un referente conocido."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 2,
            "partes_pintadas": 1,
            "color": "#2563eb",
            "leyenda": "Mitad llena = 20 botones · Frasco completo = 2 mitades",
        },
    },
    "P-MA02-10-A": {
        "pregunta_id": "P-MA02-10-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Trío de la familia de operaciones",
        "orientacion": (
            "Los números 20, 15 y 35 se relacionan en sumas y restas. Si "
            "20 + 15 = 35, observa qué número del trío resulta de 35 - 20."
        ),
        "fundamentacion_pedagogica": (
            "Agrupar visualmente el trío numérico refuerza la relación inversa "
            "entre adición y sustracción en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Parte: 20", "Parte: 15", "Total: 35"],
            "mostrar_arcos": False,
        },
    },
    "P-MA01-05-A": {
        "pregunta_id": "P-MA01-05-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Referente de 5 bolitas en el vaso pequeño",
        "orientacion": (
            "Observa las 5 bolitas del vaso pequeño e imagina aproximadamente "
            "el doble para el vaso grande (elige entre 4, 10 o 20)."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar concretamente el referente de 5 bolitas apoya la "
            "estimación del doble sin dibujar la cantidad estimada."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Vaso pequeño (5)", "cantidad": 5, "color": "#2563eb"},
            ],
        },
    },
    "P-MA01-10-A": {
        "pregunta_id": "P-MA01-10-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Familia de operaciones: 8, 4 y 12",
        "orientacion": (
            "Usa la relación entre las dos partes (8 y 4) y el total (12) "
            "para resolver 12 - 4."
        ),
        "fundamentacion_pedagogica": (
            "Presentar la terna parte-parte-todo fortalece la comprensión de "
            "la relación inversa entre adición y sustracción en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Parte: 8", "Parte: 4", "Total: 12"],
            "mostrar_arcos": False,
        },
    },
    "P-MA04-01-B": {
        "pregunta_id": "P-MA04-01-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de valor posicional para 8 365",
        "orientacion": (
            "Ubica la columna en que se encuentra el dígito 8 (Unidad de mil) "
            "para determinar cuántas unidades representa."
        ),
        "fundamentacion_pedagogica": (
            "La tabla UM-C-D-U da acceso visual al valor posicional hasta "
            "10 000 sin escribir el valor expandido."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["UM", "C", "D", "U"],
            "filas": [["8", "3", "6", "5"]],
            "columna_destacada": 0,
            "leyenda": "UM: Unidad de mil · C: Centena · D: Decena · U: Unidad",
        },
    },
    "P-MA04-23-B": {
        "pregunta_id": "P-MA04-23-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuadrado de 5 m × 5 m en cuadrícula",
        "orientacion": (
            "Cada cuadrado interior representa 1 m². Observa las 5 filas y "
            "5 columnas que cubren el cuadrado."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula unitaria conecta el conteo de metros cuadrados con "
            "el cálculo de área del cuadrado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulo_cuadriculado",
            "columnas": 5,
            "filas": 5,
            "largo": "5 m",
            "ancho": "5 m",
        },
    },
    "P-MA04-24-B": {
        "pregunta_id": "P-MA04-24-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cubo formado por 3 pisos iguales",
        "orientacion": (
            "Cada piso tiene 9 cubitos unitarios y el cubo grande tiene 3 "
            "pisos iguales uno sobre otro."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el cubo compuesto por 3 niveles iguales apoya el "
            "cálculo de volumen por capas en 4.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "3 pisos (9 cubitos por piso)",
        },
    },
    "P-MA05-19-B": {
        "pregunta_id": "P-MA05-19-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Medición en regla desde 3 cm hasta 6,5 cm",
        "orientacion": (
            "Calcula primero cuántos centímetros mide el clip desde la marca "
            "3 hasta 6,5 y luego convierte a milímetros (1 cm = 10 mm)."
        ),
        "fundamentacion_pedagogica": (
            "Representar el tramo sobre una regla graduada evita el error "
            "frecuente de leer el extremo final (6,5) ignorando el inicio en 3."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 2,
            "max": 8,
            "paso_marcas": 1,
            "marcas_etiquetadas": [2, 3, 4, 5, 6, 7, 8],
            "marcas_ocultas": [],
            "saltos": [
                {"desde": 3, "hasta": 6.5, "etiqueta": "Largo del clip (?)"},
            ],
        },
    },
    "P-MA05-20-B": {
        "pregunta_id": "P-MA05-20-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de milímetros a centímetros",
        "orientacion": (
            "Usa la equivalencia 10 mm = 1 cm para convertir los 450 mm a "
            "centímetros."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de equivalencia mm ↔ cm apoya la división por 10 en "
            "conversiones de longitud."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Milímetros (mm)", "Centímetros (cm)"],
            "filas": [
                ["10 mm", "1 cm"],
                ["100 mm", "10 cm"],
                ["450 mm", "? cm"],
            ],
        },
    },
    "P-MA04-26-B": {
        "pregunta_id": "P-MA04-26-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Resultados obtenidos en 10 lanzamientos",
        "orientacion": (
            "Revisa los resultados del dado del 1 al 6 e identifica cuál cara "
            "no apareció ninguna vez (frecuencia 0)."
        ),
        "fundamentacion_pedagogica": (
            "Desplegar los 10 lanzamientos en tarjetas separadas facilita "
            "comprobar qué número del 1 al 6 está ausente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["2", "5", "2", "1", "6", "4", "2", "5", "1", "4"],
            "mostrar_arcos": False,
        },
    },
    "P-MA04-27-B": {
        "pregunta_id": "P-MA04-27-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico de barras de mascotas atendidas",
        "orientacion": (
            "Lee el valor intermedio de Gatos (entre 30 y 40) y de Aves "
            "(entre 10 y 20) y luego súmalos."
        ),
        "fundamentacion_pedagogica": (
            "Graficar las barras sobre la escala de 10 en 10 permite visualizar "
            "los valores intermedios exactamente como describe el enunciado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 50,
            "paso_eje": 10,
            "etiqueta_y": "Mascotas",
            "barras": [
                {"etiqueta": "Perros", "valor": 40, "color": "#2563eb"},
                {"etiqueta": "Gatos", "valor": 35, "color": "#059669"},
                {"etiqueta": "Aves", "valor": 15, "color": "#d97706"},
            ],
        },
    },
    "P-MA05-23-B": {
        "pregunta_id": "P-MA05-23-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Páginas leídas por día (4 días)",
        "orientacion": (
            "Observa las páginas leídas cada día (10, 12, 14 y 12). Piensa "
            "en qué altura quedarían las 4 barras si se nivelaran por igual."
        ),
        "fundamentacion_pedagogica": (
            "El gráfico de barras ofrece una interpretación visual del "
            "promedio diario como nivelación equitativa."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 16,
            "paso_eje": 2,
            "etiqueta_y": "Páginas",
            "barras": [
                {"etiqueta": "Día 1", "valor": 10, "color": "#2563eb"},
                {"etiqueta": "Día 2", "valor": 12, "color": "#059669"},
                {"etiqueta": "Día 3", "valor": 14, "color": "#d97706"},
                {"etiqueta": "Día 4", "valor": 12, "color": "#059669"},
            ],
        },
    },
    "P-MA05-24-B": {
        "pregunta_id": "P-MA05-24-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Contenido de la bolsa: 9 rojas y 1 azul",
        "orientacion": (
            "Compara la cantidad de bolitas rojas frente a la única bolita "
            "azul para describir la posibilidad de sacar la azul."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar la proporción 9 a 1 en fichas concretas apoya distinguir "
            "entre un evento poco posible y un evento imposible."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Rojas (9)", "cantidad": 9, "color": "#dc2626"},
                {"etiqueta": "Azul (1)", "cantidad": 1, "color": "#2563eb"},
            ],
        },
    },
    "P-MA05-08-B": {
        "pregunta_id": "P-MA05-08-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Número mixto 2 1/3 expresado en tercios",
        "orientacion": (
            "Cuenta cuántos tercios pintados hay en total considerando los 2 "
            "enteros completos y el tercio adicional."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los dos enteros divididos en tercios junto al tercio "
            "extra hace tangible la conversión a fracción impropia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Entero 1", "partes_totales": 3, "partes_pintadas": 3, "color": "#2563eb"},
                {"etiqueta": "Entero 2", "partes_totales": 3, "partes_pintadas": 3, "color": "#2563eb"},
                {"etiqueta": "Parte 1/3", "partes_totales": 3, "partes_pintadas": 1, "color": "#059669"},
            ],
        },
    },
    "P-MA05-09-B": {
        "pregunta_id": "P-MA05-09-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Sustracción de 2/3 - 1/6 con barra de referencia",
        "orientacion": (
            "Observa a cuántos sextos equivale 2/3 usando la barra de abajo "
            "y luego quita 1/6."
        ),
        "fundamentacion_pedagogica": (
            "Alinear tercios y sextos facilita hallar un denominador común "
            "antes de restar fracciones heterogéneas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "2/3", "partes_totales": 3, "partes_pintadas": 2, "color": "#2563eb"},
                {"etiqueta": "Quitar 1/6", "partes_totales": 6, "partes_pintadas": 1, "color": "#dc2626"},
                {"etiqueta": "Referencia en sextos", "partes_totales": 6, "partes_pintadas": 0, "color": "#94a3b8"},
            ],
        },
    },
    "P-MA05-10-B": {
        "pregunta_id": "P-MA05-10-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Cuadrícula de 100 centésimos para 3/4",
        "orientacion": (
            "La cuadrícula tiene 100 centésimos (1 entero). Cuenta cuántos "
            "centésimos equivalen a 3 de las 4 partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 3/4 sobre una cuadrícula de 100 cuadritos conecta "
            "la fracción con su expresión decimal en centésimos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_cien",
            "filas": 10,
            "columnas": 10,
            "cuadritos_pintados": 75,
            "color": "#2563eb",
            "leyenda": "3/4 del entero de 100 centésimos",
        },
    },
    "P-MA04-18-B": {
        "pregunta_id": "P-MA04-18-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Reflexión respecto de un eje vertical",
        "orientacion": (
            "Observa que el punto P está a 3 cuadritos a la izquierda del eje "
            "vertical destacado. Al reflejarse, mantiene la misma distancia al otro lado."
        ),
        "fundamentacion_pedagogica": (
            "Destacar el eje vertical de simetría junto al punto P apoya la "
            "comprensión de equidistancia en la reflexión axial."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -5,
            "max": 5,
            "punto": {"x": -3, "y": 2, "etiqueta": "P (3 a la izq.)"},
            "destacar_eje": "y",
            "leyenda": "Eje vertical de simetría destacado",
        },
    },
    "P-MA05-16-B": {
        "pregunta_id": "P-MA05-16-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Rectángulo en el primer cuadrante",
        "orientacion": (
            "Ubica los vértices A(1, 1), B(5, 1) y C(5, 4) en el primer "
            "cuadrante para identificar las coordenadas del vértice D."
        ),
        "fundamentacion_pedagogica": (
            "Proveer el primer cuadrante rotulado facilita alinear el cuarto "
            "vértice D con la columna de A y la fila de C sin marcar D."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "primer_cuadrante",
            "max_x": 6,
            "max_y": 6,
            "recorrido": {"x": 5, "y": 4},
            "etiqueta_punto": "C(5, 4)",
        },
    },
    "P-MA05-17-B": {
        "pregunta_id": "P-MA05-17-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Caras opuestas en un cubo",
        "orientacion": (
            "Observa la cara superior (techo) y la cara inferior (piso) del "
            "cubo: mantienen siempre la misma distancia sin cortarse."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el cubo en perspectiva apoya distinguir caras opuestas "
            "(paralelas) de caras adyacentes (perpendiculares)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "techo y piso",
        },
    },
    "P-MA03-12-B": {
        "pregunta_id": "P-MA03-12-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Patrón numérico decreciente",
        "orientacion": (
            "Calcula cuánto disminuye de un término al siguiente (75 → 68 → 61 → 54) "
            "y aplica la misma resta para completar ?."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los términos en tarjetas ordenadas facilita identificar "
            "la diferencia constante (-7) sin revelarla."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["75", "68", "61", "54", "?"],
            "mostrar_arcos": True,
        },
    },
    "P-MA06-09-B": {
        "pregunta_id": "P-MA06-09-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla Cantidad → Precio de cuadernos",
        "orientacion": (
            "Observa el precio de 1 cuaderno ($900) y cómo crece la tabla "
            "proporcionalmente para calcular el precio de 7 cuadernos."
        ),
        "fundamentacion_pedagogica": (
            "Organizar la relación funcional en tabla vertical facilita "
            "extender la regla multiplicativa hasta x = 7."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Cuadernos (x)",
            "encabezado_salida": "Precio ($)",
            "filas": [
                ["1", "900"],
                ["2", "1 800"],
                ["3", "2 700"],
                ["4", "3 600"],
                ["7", "?"],
            ],
        },
    },
    # =========================================================================
    # SUBLOTE 4.4 (23 implementados + 1 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA04-03-B": {
        "pregunta_id": "P-MA04-03-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Alineación posicional de tres sumandos",
        "orientacion": (
            "Suma los tres números columna por columna comenzando por las "
            "unidades (U) y registrando las reservas en cada columna."
        ),
        "fundamentacion_pedagogica": (
            "Alinear 248, 176 y 319 en columnas C-D-U organiza el algoritmo "
            "de adición con múltiples sumandos y reserva."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["2", "4", "8"],
                ["1", "7", "6"],
                ["3", "1", "9"],
            ],
        },
    },
    "P-MA04-05-B": {
        "pregunta_id": "P-MA04-05-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Descomposición posicional para 215 × 3",
        "orientacion": (
            "Multiplica por 3 las centenas (200), decenas (10) y unidades (5) "
            "por separado y luego suma los tres productos parciales."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de descomposición posicional apoya la multiplicación "
            "por un dígito sin ejecutar las operaciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Parte de 215", "Multiplicar por 3", "Producto parcial"],
            "filas": [
                ["200", "200 × 3", "?"],
                ["10", "10 × 3", "?"],
                ["5", "5 × 3", "?"],
            ],
        },
    },
    "P-MA04-06-B": {
        "pregunta_id": "P-MA04-06-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "96 semillas en decenas y unidades para repartir en 3",
        "orientacion": (
            "Observa las 9 decenas y 6 unidades que forman 96. Reparte por "
            "separado las decenas y las unidades en 3 maceteros iguales."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 96 en bloques base 10 facilita la división exacta "
            "por 3 mediante reparto posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "96 semillas a repartir en 3", "decenas": 9, "unidades": 6, "color": "#059669"}
            ],
        },
    },
    "P-MA04-07-B": {
        "pregunta_id": "P-MA04-07-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Reparto de $1 200 entre 4 amigos",
        "orientacion": (
            "La barra completa representa $1 200 repartidos en 4 partes "
            "iguales. Calcula cuánto corresponde a 1 parte."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de barra en 4 partes iguales concretiza el reparto "
            "equitativo del costo del regalo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 4,
            "partes_pintadas": 1,
            "color": "#2563eb",
            "leyenda": "Total regalo = $1 200 · Repartido en 4 partes iguales",
        },
    },
    "P-MA05-01-B": {
        "pregunta_id": "P-MA05-01-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Redondeo de 3 682 400 a la centena de mil",
        "orientacion": (
            "Ubica la columna de las centenas de mil (CM = 6) y observa el "
            "dígito inmediato a su derecha (DM = 8) para decidir si sube o se mantiene."
        ),
        "fundamentacion_pedagogica": (
            "Destacar la posición de la centena de mil en tabla posicional "
            "guía el procedimiento de redondeo en números hasta millones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["UMi", "CM", "DM", "UM", "C", "D", "U"],
            "filas": [["3", "6", "8", "2", "4", "0", "0"]],
            "columna_destacada": 1,
            "leyenda": "Fíjate en el dígito a la derecha de CM (8 ≥ 5).",
        },
    },
    "P-MA05-03-B": {
        "pregunta_id": "P-MA05-03-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Modelo de área para 25 × 38 sillas",
        "orientacion": (
            "Descompón 25 en 20 + 5 y 38 en 30 + 8; calcula los cuatro "
            "productos parciales y súmalos."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de doble entrada vincula el problema de filas y sillas "
            "con la multiplicación por productos parciales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "doble_entrada",
            "titulo_filas": "25 = 20 + 5",
            "titulo_columnas": "38 = 30 + 8",
            "filas": ["20", "5"],
            "columnas": ["30", "8"],
            "texto_celda": "?",
        },
    },
    "P-MA03-01-B": {
        "pregunta_id": "P-MA03-01-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Conteo de 10 en 10 desde 685",
        "orientacion": (
            "Sigue los saltos de +10 desde 685 hasta 695 y determina qué "
            "número sigue al cruzar la centena."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica con saltos +10 apoya el cambio de centena "
            "(de 695 a la siguiente decena) sin revelar el destino."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 675,
            "max": 715,
            "paso_marcas": 10,
            "marcas_etiquetadas": [675, 685, 695, 715],
            "marcas_ocultas": [705],
            "saltos": [
                {"desde": 685, "hasta": 695, "etiqueta": "+10"},
            ],
            "salto_incognita": {
                "desde": 695,
                "hasta": 705,
                "etiqueta": "+10",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA05-21-B": {
        "pregunta_id": "P-MA05-21-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Lados del rectángulo con perímetro 20 cm",
        "orientacion": (
            "Un rectángulo tiene 2 largos iguales (7 cm cada uno) y 2 anchos "
            "iguales. Resta ambos largos al perímetro total (20 cm) y reparte en 2."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar los cuatro lados en tabla evita el error común de "
            "restar el largo solo una vez al perímetro."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Lado del rectángulo", "Medida"],
            "filas": [
                ["Largo superior", "7 cm"],
                ["Largo inferior", "7 cm"],
                ["Ancho izquierdo", "? cm"],
                ["Ancho derecho", "? cm"],
                ["Perímetro total", "20 cm"],
            ],
        },
    },
    "P-MA05-22-B": {
        "pregunta_id": "P-MA05-22-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Base y altura perpendicular del paralelogramo",
        "orientacion": (
            "Para calcular el área usa la base (9 cm) y la altura perpendicular "
            "(4 cm), no el lado inclinado (6 cm)."
        ),
        "fundamentacion_pedagogica": (
            "Destacar la altura perpendicular con línea punteada ayuda a "
            "discriminar el dato pertinente frente al lado oblicuo distractor."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "trapecio",
            "base_mayor": "9 cm",
            "base_menor": "9 cm",
            "altura": "4 cm",
        },
    },
    "P-MA03-18-B": {
        "pregunta_id": "P-MA03-18-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Ángulo recto dividido en dos mitades iguales",
        "orientacion": (
            "El ángulo completo mide 90° y se divide exactamente por la mitad "
            "en dos ángulos iguales."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el ángulo de 90° partido en dos sectores congruentes "
            "conecta el doblado geométrico con la división por 2."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "angulo_complementario",
            "angulo_conocido": "Mitad (?)",
            "angulo_incognita": "Mitad (?)",
        },
    },
    "P-MA03-21-B": {
        "pregunta_id": "P-MA03-21-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Rectángulo de 5 cm de largo y 2 cm de ancho",
        "orientacion": (
            "Recuerda sumar los cuatro lados del contorno del rectángulo "
            "(dos lados de 5 cm y dos lados de 2 cm)."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el rectángulo con sus medidas ayuda a no olvidar los dos "
            "lados opuestos al calcular el perímetro."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulo_cuadriculado",
            "columnas": 5,
            "filas": 2,
            "largo": "5 cm",
            "ancho": "2 cm",
        },
    },
    "P-MA05-25-B": {
        "pregunta_id": "P-MA05-25-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Proporción de fichas rojas en Bolsa A y Bolsa B",
        "orientacion": (
            "Compara qué fracción del total de fichas es roja en la Bolsa A "
            "(2 de 4) frente a la Bolsa B (3 de 10)."
        ),
        "fundamentacion_pedagogica": (
            "Alinear ambas bolsas en barras del mismo entero corrige el sesgo "
            "de fijarse solo en que 3 rojas > 2 rojas ignorando el total."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Bolsa A (2/4 rojas)", "partes_totales": 4, "partes_pintadas": 2, "color": "#dc2626"},
                {"etiqueta": "Bolsa B (3/10 rojas)", "partes_totales": 10, "partes_pintadas": 3, "color": "#dc2626"},
            ],
        },
    },
    "P-MA05-26-B": {
        "pregunta_id": "P-MA05-26-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de ventas semanales de cuadernos",
        "orientacion": (
            "Suma las ventas de lunes (35) y martes (45) y réstalas al total "
            "de 120 cuadernos para completar el miércoles."
        ),
        "fundamentacion_pedagogica": (
            "Organizar las ventas parciales junto al total en tabla facilita "
            "hallar el dato faltante por diferencia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Día", "Cuadernos vendidos"],
            "filas": [
                ["Lunes", "35"],
                ["Martes", "45"],
                ["Miércoles", "?"],
                ["Total", "120"],
            ],
        },
    },
    "P-MA03-23-B": {
        "pregunta_id": "P-MA03-23-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de encuesta de talleres (30 estudiantes)",
        "orientacion": (
            "Suma los estudiantes de Arte (12) y Música (10) y calcula "
            "cuántos faltan para completar el total de 30 estudiantes."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de frecuencias con total explícito visibiliza la "
            "relación parte-todo para calcular la categoría restante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Taller", "Estudiantes"],
            "filas": [
                ["Arte", "12"],
                ["Música", "10"],
                ["Deportes", "?"],
                ["Total", "30"],
            ],
        },
    },
    "P-MA05-11-B": {
        "pregunta_id": "P-MA05-11-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación de tiempos en milésimas",
        "orientacion": (
            "Compara los tiempos de izquierda a derecha completando con ceros "
            "hasta la milésima para hallar el menor tiempo."
        ),
        "fundamentacion_pedagogica": (
            "Alinear 12,085, 12,120 y 12,090 en tabla posicional facilita "
            "comparar decimales con distinta cantidad de cifras."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Corredor/a", "Entero", ",", "d", "c", "m"],
            "filas": [
                ["Ana", "12", ",", "0", "8", "5"],
                ["Bruno", "12", ",", "1", "2", "0"],
                ["Carla", "12", ",", "0", "9", "0"],
            ],
        },
    },
    "P-MA05-12-B": {
        "pregunta_id": "P-MA05-12-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Sustracción decimal alineada: 5 - 1,375",
        "orientacion": (
            "Escribe el entero 5 como 5,000 para alinear las comas decimales "
            "y realizar el canje desde las unidades hasta los milésimos."
        ),
        "fundamentacion_pedagogica": (
            "Explicitar 5,000 en columnas decimales evita el error clásico de "
            "bajar directamente las cifras ,375 sin restarlas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["U", ",", "d", "c", "m"],
            "filas": [
                ["5", ",", "0", "0", "0"],
                ["1", ",", "3", "7", "5"],
            ],
        },
    },
    "P-MA06-03-B": {
        "pregunta_id": "P-MA06-03-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Simplificación visual de la razón 6 : 9",
        "orientacion": (
            "Observa las 6 fichas de la primera fila y las 9 fichas de la "
            "segunda fila. Piensa en cuántos grupos iguales de 3 puedes formar en cada fila."
        ),
        "fundamentacion_pedagogica": (
            "Alinear 6 y 9 fichas discretas apoya la simplificación de razones "
            "por agrupamiento común."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Antecedente (6)", "cantidad": 6, "color": "#2563eb"},
                {"etiqueta": "Consecuente (9)", "cantidad": 9, "color": "#059669"},
            ],
        },
    },
    "P-MA06-04-B": {
        "pregunta_id": "P-MA06-04-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Cuadrícula porcentual para el decimal 0,5",
        "orientacion": (
            "El decimal 0,5 equivale a la mitad del entero de 100 cuadritos. "
            "Observa cuántos cuadritos de 100 están pintados."
        ),
        "fundamentacion_pedagogica": (
            "Conectar 0,5 con la mitad sombreada de la cuadrícula 10×10 "
            "relaciona decimales y porcentajes sin escribir el resultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_cien",
            "filas": 10,
            "columnas": 10,
            "cuadritos_pintados": 50,
            "color": "#2563eb",
            "leyenda": "0,5 = 5 décimos de un entero de 100 partes",
        },
    },
    "P-MA05-18-B": {
        "pregunta_id": "P-MA05-18-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Comparación de dos cuadrados a escala",
        "orientacion": (
            "Compara el tamaño del cuadrado A (lado 4 cm) con el cuadrado B "
            "(lado 8 cm). Recuerda que figuras congruentes tienen igual forma y tamaño."
        ),
        "fundamentacion_pedagogica": (
            "Dibujar ambos cuadrados a escala 1:2 evidencia la diferencia de "
            "tamaño para evaluar el concepto de congruencia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulos_comparados",
            "rect_a": {"etiqueta": "Cuadrado A", "w": 2, "h": 2, "dim": "4 cm × 4 cm"},
            "rect_b": {"etiqueta": "Cuadrado B", "w": 4, "h": 4, "dim": "8 cm × 8 cm"},
        },
    },
    "P-MA03-16-B": {
        "pregunta_id": "P-MA03-16-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Aristas (bordes) de un cubo en perspectiva",
        "orientacion": (
            "Cuenta los bordes (aristas) de la cara superior, los de la cara "
            "inferior y los verticales que las unen, incluyendo los punteados."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el cubo con aristas ocultas en línea punteada facilita "
            "el conteo sistemático por capas sin omitir bordes posteriores."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "aristas = bordes",
        },
    },
    "P-MA06-14-B": {
        "pregunta_id": "P-MA06-14-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Hexágono regular (ángulo interior de 120°)",
        "orientacion": (
            "Cada ángulo interior del hexágono regular mide 120°. Calcula "
            "cuántos ángulos de 120° caben exactamente en un vértice de 360°."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el hexágono regular apoya la conexión entre su ángulo "
            "interior y el ángulo completo de 360° en un teselado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "poligono_regular",
            "lados": 6,
            "leyenda": "Hexágono regular: ángulo interior = 120°",
        },
    },
    "P-MA06-10-B": {
        "pregunta_id": "P-MA06-10-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuadrado de lado a = 7 cm",
        "orientacion": (
            "Sustituye a = 7 cm en la expresión del perímetro 4a (4 veces la "
            "medida del lado)."
        ),
        "fundamentacion_pedagogica": (
            "Relacionar la expresión algebraica 4a con los cuatro lados del "
            "cuadrado da sentido geométrico a la evaluación de expresiones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cuadrado",
            "lado": "a = 7 cm",
        },
    },
    "P-MA07-08-B": {
        "pregunta_id": "P-MA07-08-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de proporcionalidad inversa",
        "orientacion": (
            "Al aumentar al doble la cantidad de trabajadores (de 4 a 8), "
            "recuerda cómo varía el tiempo en una proporcionalidad inversa."
        ),
        "fundamentacion_pedagogica": (
            "Ordenar las variables en tabla favorece verificar que el producto "
            "trabajadores × horas se mantiene constante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Trabajadores",
            "encabezado_salida": "Horas",
            "filas": [
                ["4", "6"],
                ["8", "?"],
            ],
        },
    },
}

SIN_APOYO_FASE_14: dict[str, dict] = {
    # Sublote 4.1 (6 no requiere apoyo)
    "P-MA04-02-A": {
        "pregunta_id": "P-MA04-02-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la estrategia de cálculo mental 'doble del doble' para 9 × 4; "
            "mostrar los pasos intermedios en esquema sustituiría el cálculo mental."
        ),
    },
    "P-MA04-04-A": {
        "pregunta_id": "P-MA04-04-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual de la multiplicación por 0 (9 bandejas vacías); "
            "el enunciado ya describe directamente la situación concreta."
        ),
    },
    "P-MA05-02-A": {
        "pregunta_id": "P-MA05-02-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo mental anexando ceros en múltiplos de 10 (40 × 50); "
            "no requiere soporte visual adicional."
        ),
    },
    "P-MA03-18-A": {
        "pregunta_id": "P-MA03-18-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa reconocimiento directo de la medida estándar del ángulo recto "
            "a partir de un referente cotidiano conocido (esquina de hoja)."
        ),
    },
    "P-MA06-21-A": {
        "pregunta_id": "P-MA06-21-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa propiedad conceptual de congruencia entre ángulos alternos "
            "internos; rotular ambos ángulos en un esquema revelaría la medida."
        ),
    },
    "P-MA04-17-A": {
        "pregunta_id": "P-MA04-17-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa visualización mental de simetría axial vertical en letras "
            "mayúsculas (A vs F); dibujarlas con eje vertical mostraría directamente la respuesta."
        ),
    },
    # Sublote 4.2 (4 no requiere apoyo)
    "P-MA03-04-A": {
        "pregunta_id": "P-MA03-04-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo mental completando a la decena más cercana (38 + 25); "
            "mostrar la descomposición escrita sustituiría la estrategia mental evaluada."
        ),
    },
    "P-MA06-01-A": {
        "pregunta_id": "P-MA06-01-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa identificación directa de un número primo entre 9, 15, 17 y 21; "
            "listar sus divisores en una tabla revelaría de inmediato la respuesta."
        ),
    },
    "P-MA04-25-B": {
        "pregunta_id": "P-MA04-25-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual de la variabilidad en experimentos aleatorios "
            "repetidos; no requiere esquema gráfico adicional."
        ),
    },
    "P-MA04-16-B": {
        "pregunta_id": "P-MA04-16-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa imaginación espacial de la vista frontal de un cono; "
            "dibujar el cono de frente mostraría literalmente un triángulo."
        ),
    },
    # Sublote 4.3 (3 no requiere apoyo)
    "P-MA02-06-A": {
        "pregunta_id": "P-MA02-06-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la estrategia de cálculo mental 'uno más, uno menos' (9 + 7 → 10 + ___), "
            "ya explicada explícitamente en el enunciado."
        ),
    },
    "P-MA08-01-A": {
        "pregunta_id": "P-MA08-01-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo simbólico directo de multiplicación de enteros negativos "
            "((-8) × (-7)) aplicando la regla de los signos."
        ),
    },
    "P-MA04-02-B": {
        "pregunta_id": "P-MA04-02-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo mental con 'doblar y dividir por 2' (8 × 5 → 4 × 10), "
            "transformación ya proporcionada en el enunciado."
        ),
    },
    # Sublote 4.4 (1 no requiere apoyo)
    "P-MA04-04-B": {
        "pregunta_id": "P-MA04-04-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa aplicación directa de la propiedad del elemento neutro en la "
            "división (135 ÷ 1); no requiere representación gráfica adicional."
        ),
    },
}
