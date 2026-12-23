"""Catálogo de ampliación de apoyos pedagógicos inclusivos — Fase 1.3 (96 preguntas).

Organizado en cuatro sublotes de 24 preguntas (Sublotes 3.1, 3.2, 3.3 y 3.4),
equilibrados entre las 6 familias diagnósticas y los cursos de 1.º a 8.º básico.
Se integra automáticamente en `sigra.apoyos_pedagogicos` sin modificar los 72
registros previamente validados (24 piloto + 48 Fase 1.2).
"""

from __future__ import annotations

APOYOS_FASE_13: dict[str, dict] = {
    # =========================================================================
    # SUBLOTE 3.1 (21 implementados + 3 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA01-09-A": {
        "pregunta_id": "P-MA01-09-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Colecciones de lápices para juntar",
        "orientacion": (
            "Observa los 7 lápices iniciales de Matías y los 5 lápices que le "
            "regalan para juntarlos en un total."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar ambas cantidades en fichas concretas alineadas apoya la "
            "comprensión de la adición como acción de juntar en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Tenía (7)", "cantidad": 7, "color": "#2563eb"},
                {"etiqueta": "Regalan (5)", "cantidad": 5, "color": "#059669"},
            ],
        },
    },
    "P-MA02-01-A": {
        "pregunta_id": "P-MA02-01-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Recta de estaciones de 10 en 10",
        "orientacion": (
            "Observa el avance de 10 en 10 desde 170 hasta 190 y determina "
            "qué número corresponde a la siguiente estación."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica con saltos de +10 facilita el paso por el cambio "
            "de centena sin exponer el número siguiente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 160,
            "max": 210,
            "paso_marcas": 10,
            "marcas_etiquetadas": [160, 170, 180, 190, 210],
            "marcas_ocultas": [200],
            "saltos": [
                {"desde": 170, "hasta": 180, "etiqueta": "+10"},
                {"desde": 180, "hasta": 190, "etiqueta": "+10"},
            ],
            "salto_incognita": {
                "desde": 190,
                "hasta": 200,
                "etiqueta": "+10",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA03-05-A": {
        "pregunta_id": "P-MA03-05-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de valor posicional para 742",
        "orientacion": (
            "Fíjate en la columna que ocupa el dígito 7 dentro del número 742 "
            "para indicar cuántas unidades representa."
        ),
        "fundamentacion_pedagogica": (
            "La tabla Centenas-Decenas-Unidades da acceso visual al valor "
            "posicional sin escribir la equivalencia en unidades."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [["7", "4", "2"]],
            "columna_destacada": 0,
        },
    },
    "P-MA04-10-A": {
        "pregunta_id": "P-MA04-10-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Un entero completo y medio entero",
        "orientacion": (
            "Observa el entero completo pintado arriba y la mitad del segundo "
            "entero abajo para escribir el número mixto."
        ),
        "fundamentacion_pedagogica": (
            "Representar dos barras iguales con una completa y la otra a la mitad "
            "vincula la cantidad concreta con la escritura de número mixto."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Entero 1", "partes_totales": 2, "partes_pintadas": 2, "color": "#2563eb"},
                {"etiqueta": "Entero 2", "partes_totales": 2, "partes_pintadas": 1, "color": "#059669"},
            ],
        },
    },
    "P-MA05-10-A": {
        "pregunta_id": "P-MA05-10-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Comparación de 1/2 con décimos",
        "orientacion": (
            "Compara la parte pintada de 1/2 con la barra de 10 décimos de abajo "
            "para ver cuántos décimos equivalen a la mitad."
        ),
        "fundamentacion_pedagogica": (
            "Alinear medios y décimos permite conectar fracciones simples con "
            "su representación decimal sin mostrar el decimal resultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "1/2", "partes_totales": 2, "partes_pintadas": 1, "color": "#2563eb"},
                {"etiqueta": "Décimos (10 partes)", "partes_totales": 10, "partes_pintadas": 0, "color": "#94a3b8"},
            ],
        },
    },
    "P-MA06-05-A": {
        "pregunta_id": "P-MA06-05-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Enteros completos y quintos para 17/5",
        "orientacion": (
            "Cuenta cuántos enteros completos de 5 quintos se forman con 17/5 "
            "y cuántos quintos quedan en el último entero."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 17 quintos distribuidos en barras de 5 partes facilita "
            "la conversión a número mixto con comprensión conceptual."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Entero 1", "partes_totales": 5, "partes_pintadas": 5, "color": "#2563eb"},
                {"etiqueta": "Entero 2", "partes_totales": 5, "partes_pintadas": 5, "color": "#2563eb"},
                {"etiqueta": "Entero 3", "partes_totales": 5, "partes_pintadas": 5, "color": "#2563eb"},
                {"etiqueta": "Entero 4", "partes_totales": 5, "partes_pintadas": 2, "color": "#059669"},
            ],
        },
    },
    "P-MA07-04-A": {
        "pregunta_id": "P-MA07-04-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barra porcentual del 20 % de 150",
        "orientacion": (
            "El 100 % corresponde a 150 y está dividido en 5 partes iguales de "
            "20 % cada una. Calcula el valor de 1 parte."
        ),
        "fundamentacion_pedagogica": (
            "Relacionar el 20 % con una de cinco partes iguales del total 150 "
            "fortalece el sentido proporcional del porcentaje."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 5,
            "partes_pintadas": 1,
            "color": "#059669",
            "leyenda": "Total barra = 150 (100 %), dividida en 5 tramos de 20 %",
        },
    },
    "P-MA01-11-B": {
        "pregunta_id": "P-MA01-11-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Secuencia numérica decreciente",
        "orientacion": (
            "Observa cuánto disminuye el número de una tarjeta a la siguiente "
            "para descubrir el término que falta."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los términos decrecientes en tarjetas secuenciales ayuda "
            "a identificar la regularidad constante en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["18", "16", "14", "12", "?"],
            "mostrar_arcos": True,
        },
    },
    "P-MA03-12-A": {
        "pregunta_id": "P-MA03-12-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Patrón en diagonal de la tabla del 100",
        "orientacion": (
            "Observa cómo cambian las decenas y las unidades de un número al "
            "siguiente en la secuencia."
        ),
        "fundamentacion_pedagogica": (
            "Presentar la secuencia diagonal en tarjetas separadas facilita "
            "identificar la regla aditiva (+11) sin explicitarla."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["12", "23", "34", "45", "?"],
            "mostrar_arcos": True,
        },
    },
    "P-MA04-14-A": {
        "pregunta_id": "P-MA04-14-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para □ + 8 = 17",
        "orientacion": (
            "Ambos platillos tienen el mismo valor total. Busca qué número "
            "debe ocupar □ para equilibrar 17."
        ),
        "fundamentacion_pedagogica": (
            "La balanza en equilibrio concretiza la igualdad simbólica con "
            "incógnita aditiva en 4.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {
                "tipo": "bloques_algebraicos",
                "grupos": 1,
                "expresion": "□ + 8",
                "etiqueta": "□ + 8",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "17",
                "etiqueta": "17",
            },
        },
    },
    "P-MA08-07-A": {
        "pregunta_id": "P-MA08-07-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Evaluación de la función f(x) = 4x",
        "orientacion": (
            "Sustituye x = -3 en la regla f(x) = 4x respetando la regla de los "
            "signos en la multiplicación."
        ),
        "fundamentacion_pedagogica": (
            "La tabla Entrada → Salida vincula la evaluación puntual de una "
            "función lineal con valores de referencia positivos y negativos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "x",
            "encabezado_salida": "f(x) = 4x",
            "filas": [
                ["1", "4"],
                ["0", "0"],
                ["-1", "-4"],
                ["-3", "?"],
            ],
        },
    },
    "P-MA03-15-A": {
        "pregunta_id": "P-MA03-15-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Vista 3D de un cubo",
        "orientacion": (
            "Observa el cubo completo (frente, atrás, arriba, abajo y costados) "
            "e imagina todas sus caras cuadradas al abrirlo."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el cubo en perspectiva con aristas ocultas apoya la "
            "visualización espacial de sus caras sin dibujar la red ya contada."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "caras iguales",
        },
    },
    "P-MA06-14-A": {
        "pregunta_id": "P-MA06-14-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Ángulo interior de un cuadrado en un vértice",
        "orientacion": (
            "Cada esquina de un cuadrado mide 90°. Piensa cuántos ángulos de "
            "90° se juntan en un punto para completar 360°."
        ),
        "fundamentacion_pedagogica": (
            "Destacar el cuadrado como pieza unitaria de 90° apoya el cálculo "
            "de teselación alrededor de un vértice (360°)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cuadrado",
            "lado": "lado",
            "etiqueta_interior": "Cada esquina = 90°",
        },
    },
    "P-MA08-12-B": {
        "pregunta_id": "P-MA08-12-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Esquema de escalera apoyada en el muro",
        "orientacion": (
            "Identifica la escalera como hipotenusa (13 m), la distancia al muro "
            "como cateto (5 m) y la altura buscada como el otro cateto."
        ),
        "fundamentacion_pedagogica": (
            "Modelar la situación contextual en un triángulo rectángulo evita "
            "confundir la hipotenusa con uno de los catetos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_rectangulo",
            "cateto_a": "?",
            "cateto_b": "5 m",
            "hipotenusa": "13 m",
        },
    },
    "P-MA02-17-A": {
        "pregunta_id": "P-MA02-17-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Avance de una semana en el calendario",
        "orientacion": (
            "Parte en el 5 de mayo y avanza una semana completa (7 días) "
            "hacia la derecha."
        ),
        "fundamentacion_pedagogica": (
            "Representar los días consecutivos en una recta apoya el conteo "
            "de una semana sin marcar la fecha de llegada."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 4,
            "max": 14,
            "paso_marcas": 1,
            "marcas_etiquetadas": [4, 5, 6, 7, 8, 9, 10, 11, 13, 14],
            "marcas_ocultas": [12],
            "punto_inicio": 5,
            "direccion_flecha": {
                "desde": 5,
                "sentido": "derecha",
                "etiqueta": "Avanza 1 semana (7 días) →",
            },
        },
    },
    "P-MA04-22-A": {
        "pregunta_id": "P-MA04-22-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Equivalencia de metros y centímetros",
        "orientacion": (
            "Usa la equivalencia 1 m = 100 cm para convertir los 2 metros a "
            "centímetros y luego sumar los 45 cm."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar los dos tramos de la cuerda en una tabla de unidades "
            "organiza la conversión métrica sin realizar la suma."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Tramo de cuerda", "Medida original", "En centímetros"],
            "filas": [
                ["Parte en metros", "2 m", "? cm"],
                ["Parte en centímetros", "45 cm", "45 cm"],
            ],
            "leyenda": "Referencia: 1 metro = 100 centímetros",
        },
    },
    "P-MA07-10-A": {
        "pregunta_id": "P-MA07-10-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Pentágono (polígono de 5 lados)",
        "orientacion": (
            "Observa los 5 vértices del pentágono e imagina en cuántos triángulos "
            "se puede dividir trazando diagonales desde un solo vértice."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el pentágono apoya la triangulación desde un vértice "
            "para deducir la suma de sus ángulos interiores."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "poligono_regular",
            "lados": 5,
            "leyenda": "Pentágono: 5 lados y 5 vértices",
        },
    },
    "P-MA05-23-A": {
        "pregunta_id": "P-MA05-23-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Comparación visual de las tres notas",
        "orientacion": (
            "Observa la altura de las notas 5, 6 y 7. El promedio corresponde "
            "al valor de equilibrio si las tres barras quedaran a la misma altura."
        ),
        "fundamentacion_pedagogica": (
            "Representar las notas en barras da sentido intuitivo al promedio "
            "como punto de reparto equitativo o equilibrio."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 7,
            "paso_eje": 1,
            "etiqueta_y": "Nota",
            "barras": [
                {"etiqueta": "Nota 1", "valor": 5, "color": "#2563eb"},
                {"etiqueta": "Nota 2", "valor": 6, "color": "#059669"},
                {"etiqueta": "Nota 3", "valor": 7, "color": "#d97706"},
            ],
        },
    },
    "P-MA06-22-A": {
        "pregunta_id": "P-MA06-22-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Diagrama de puntos de tiempos por equipo",
        "orientacion": (
            "Compara dónde se concentran los puntos de cada equipo en la recta "
            "de segundos. Recuerda que menor tiempo significa más rápido."
        ),
        "fundamentacion_pedagogica": (
            "Graficar ambos conjuntos de datos sobre una misma escala de tiempos "
            "permite comparar visualmente sus distribuciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "puntos",
            "eje_min": 11,
            "eje_max": 19,
            "series": [
                {"etiqueta": "Equipo A (segundos)", "datos": [12, 13, 13, 14, 14], "color": "#2563eb"},
                {"etiqueta": "Equipo B (segundos)", "datos": [15, 16, 16, 17, 18], "color": "#059669"},
            ],
        },
    },
    "P-MA07-17-A": {
        "pregunta_id": "P-MA07-17-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Edades ordenadas de menor a mayor",
        "orientacion": (
            "Identifica el valor mínimo y el valor máximo del conjunto para "
            "calcular el rango (diferencia entre ambos)."
        ),
        "fundamentacion_pedagogica": (
            "Presentar los datos ordenados destaca visualmente los extremos del "
            "conjunto para facilitar el cálculo del rango."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["12", "13", "13", "14", "48"],
            "mostrar_arcos": False,
        },
    },
    "P-MA08-17-B": {
        "pregunta_id": "P-MA08-17-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Espacio muestral: moneda y dado",
        "orientacion": (
            "Cada casilla representa un resultado posible al lanzar la moneda "
            "y el dado. Cuenta los casos favorables y el total de casos posibles."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de doble entrada organiza todos los resultados equiprobables "
            "del experimento compuesto sin revelar la probabilidad final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "doble_entrada",
            "titulo_filas": "Moneda",
            "titulo_columnas": "Dado",
            "filas": ["Cara", "Sello"],
            "columnas": ["1", "2", "3", "4", "5", "6"],
            "texto_celda": "•",
        },
    },
    # =========================================================================
    # SUBLOTE 3.2 (21 implementados + 3 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA01-04-A": {
        "pregunta_id": "P-MA01-04-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Ubicación de números en la recta",
        "orientacion": (
            "Ubica los números 9, 12 y 14 en la recta numérica: el que está "
            "más a la derecha representa la cantidad mayor."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica ofrece un apoyo de acceso espacial para comparar "
            "magnitudes hasta 20 sin señalar cuál es la respuesta."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 8,
            "max": 16,
            "paso_marcas": 1,
            "marcas_etiquetadas": [8, 9, 10, 11, 12, 13, 14, 15, 16],
            "marcas_ocultas": [],
        },
    },
    "P-MA02-05-A": {
        "pregunta_id": "P-MA02-05-A",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Descomposición de 73 en decenas y unidades",
        "orientacion": (
            "Observa las 7 barras de decena y los 3 cubitos de unidad que "
            "forman el número 73."
        ),
        "fundamentacion_pedagogica": (
            "Representar 73 con bloques base 10 permite asociar las 7 decenas "
            "con su valor aditivo sin escribir la cifra faltante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Número 73", "decenas": 7, "unidades": 3, "color": "#2563eb"}
            ],
        },
    },
    "P-MA06-01-B": {
        "pregunta_id": "P-MA06-01-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Salidas periódicas en la recta de minutos",
        "orientacion": (
            "Observa los múltiplos de 6 marcados con arcos (6, 12, 18...) y "
            "compara con los saltos de 8 en 8 para hallar la primera coincidencia."
        ),
        "fundamentacion_pedagogica": (
            "Representar la frecuencia temporal en la recta numérica apoya la "
            "búsqueda del mínimo común múltiplo sin marcar el punto de encuentro."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 0,
            "max": 26,
            "paso_marcas": 2,
            "marcas_etiquetadas": [0, 6, 8, 12, 16, 18, 26],
            "marcas_ocultas": [24],
            "saltos": [
                {"desde": 0, "hasta": 6, "etiqueta": "+6"},
                {"desde": 6, "hasta": 12, "etiqueta": "+6"},
                {"desde": 12, "hasta": 18, "etiqueta": "+6"},
            ],
        },
    },
    "P-MA04-12-A": {
        "pregunta_id": "P-MA04-12-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Alineación decimal por la coma",
        "orientacion": (
            "Observa cómo se alinean las unidades, décimos y centésimos de "
            "1,4 y 0,25 respetando la coma decimal."
        ),
        "fundamentacion_pedagogica": (
            "La tabla posicional decimal previene el error frecuente de sumar "
            "décimos con centésimos sin ejecutar la adición."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Unidades", ",", "Décimos", "Centésimos"],
            "filas": [
                ["1", ",", "4", "0"],
                ["0", ",", "2", "5"],
            ],
            "leyenda": "Recuerda alinear siempre la coma decimal antes de sumar.",
        },
    },
    "P-MA05-11-A": {
        "pregunta_id": "P-MA05-11-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación decimal hasta la milésima",
        "orientacion": (
            "Compara cifra por cifra de izquierda a derecha: unidades, décimos, "
            "centésimos y milésimos."
        ),
        "fundamentacion_pedagogica": (
            "Igualar posiciones decimales en tabla ayuda a superar la creencia "
            "errónea de que un decimal con más cifras siempre es mayor."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Número", "U", ",", "d", "c", "m"],
            "filas": [
                ["0,2", "0", ",", "2", "0", "0"],
                ["0,185", "0", ",", "1", "8", "5"],
            ],
        },
    },
    "P-MA06-06-A": {
        "pregunta_id": "P-MA06-06-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barras para sumar 1 2/3 y 5/6",
        "orientacion": (
            "Compara 2/3 con la barra de referencia en sextos para expresar "
            "ambas partes con el mismo denominador."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar las fracciones en barras paralelas facilita la conversión "
            "de tercios a sextos antes de sumar con el entero."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "1 entero", "partes_totales": 6, "partes_pintadas": 6, "color": "#2563eb"},
                {"etiqueta": "2/3", "partes_totales": 3, "partes_pintadas": 2, "color": "#2563eb"},
                {"etiqueta": "5/6", "partes_totales": 6, "partes_pintadas": 5, "color": "#059669"},
            ],
        },
    },
    "P-MA08-05-A": {
        "pregunta_id": "P-MA08-05-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Estructura de aumento porcentual (+15 %)",
        "orientacion": (
            "Calcula primero cuánto corresponde al 15 % del precio inicial "
            "($20 000) y luego súmalo al precio original."
        ),
        "fundamentacion_pedagogica": (
            "Organizar el precio base (100 %), el aumento (+15 %) y el precio "
            "final (?) clarifica los pasos del cambio porcentual sin resolverlo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Concepto", "Porcentaje", "Monto ($)"],
            "filas": [
                ["Precio inicial", "100 %", "$20 000"],
                ["Aumento", "+15 %", "?"],
                ["Precio nuevo", "115 %", "?"],
            ],
        },
    },
    "P-MA01-12-B": {
        "pregunta_id": "P-MA01-12-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada: 6 + ? = 10",
        "orientacion": (
            "Observa los 6 cubos del platillo izquierdo y los 10 cubos del "
            "platillo derecho para hallar cuántos faltan."
        ),
        "fundamentacion_pedagogica": (
            "La balanza concreta traduce la igualdad 6 + ___ = 10 en equilibrio "
            "visual manipulable para 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "cubos_con_incognita", "cantidad": 6, "etiqueta": "6 + ?"},
            "derecho": {"tipo": "cubos", "cantidad": 10, "etiqueta": "10 cubos"},
        },
    },
    "P-MA02-12-B": {
        "pregunta_id": "P-MA02-12-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Secuencia numérica decreciente",
        "orientacion": (
            "Observa cuánto disminuye de 42 a 39 y de 33 a 30 para completar "
            "el número que falta."
        ),
        "fundamentacion_pedagogica": (
            "Separar los términos en tarjetas ordenadas destaca la posición "
            "intermedia faltante y facilita comprobar la regla a ambos lados."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["42", "39", "?", "33", "30"],
            "mostrar_arcos": True,
        },
    },
    "P-MA05-15-A": {
        "pregunta_id": "P-MA05-15-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para x + 14 = 32",
        "orientacion": (
            "Ambos platillos representan la misma cantidad. Determina el valor "
            "de x que sumado con 14 da 32."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de equilibrio mantiene el sentido relacional del signo "
            "igual en la resolución de ecuaciones de un paso."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "x + 14", "etiqueta": "x + 14"},
            "derecho": {"tipo": "bloque_constante", "valor": "32", "etiqueta": "32"},
        },
    },
    "P-MA07-08-A": {
        "pregunta_id": "P-MA07-08-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de proporcionalidad directa",
        "orientacion": (
            "Usa los datos conocidos (3 horas → 180 km) para hallar cuánto "
            "recorre en 1 hora y luego en 5 horas."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de valores ordenados favorece aplicar la razón unitaria "
            "en problemas de proporcionalidad directa."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Tiempo (horas)",
            "encabezado_salida": "Distancia (km)",
            "filas": [
                ["3", "180"],
                ["1", "?"],
                ["5", "?"],
            ],
        },
    },
    "P-MA01-14-A": {
        "pregunta_id": "P-MA01-14-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuerpo 3D: cubo (dado)",
        "orientacion": (
            "Observa la forma de la cara inferior del cubo que se apoya sobre "
            "la superficie plana."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el cubo en perspectiva permite observar sus caras planas "
            "sin nombrar la figura 2D que deja como huella."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "lados iguales",
        },
    },
    "P-MA03-16-A": {
        "pregunta_id": "P-MA03-16-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Vértices de un cubo en perspectiva",
        "orientacion": (
            "Cuenta las esquinas (vértices) de la cara superior y las de la "
            "cara inferior, incluyendo la esquina oculta en línea punteada."
        ),
        "fundamentacion_pedagogica": (
            "Incluir las aristas ocultas punteadas en el cubo evita omitir el "
            "vértice posterior al realizar el conteo espacial."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "vértices = esquinas",
        },
    },
    "P-MA05-17-A": {
        "pregunta_id": "P-MA05-17-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Esquina de un rectángulo (ángulo de 90°)",
        "orientacion": (
            "Observa dos lados contiguos del rectángulo que se juntan en una "
            "esquina formando un ángulo recto."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el rectángulo ayuda a distinguir lados que se cruzan "
            "en 90° de lados opuestos que nunca se cortan."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulo_cuadriculado",
            "columnas": 4,
            "filas": 2,
            "largo": "Lado horizontal",
            "ancho": "Lado vertical",
        },
    },
    "P-MA03-20-A": {
        "pregunta_id": "P-MA03-20-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Reloj análogo",
        "orientacion": (
            "Observa hacia dónde apunta la manecilla corta (horas) y recuerda "
            "que la manecilla larga cuenta los minutos de 5 en 5 desde el 12."
        ),
        "fundamentacion_pedagogica": (
            "Representar visualmente el reloj descrito en el texto brinda acceso "
            "directo a la lectura horaria sin escribir la hora digital."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "reloj_analogo",
            "hora": 4,
            "minutos": 15,
        },
    },
    "P-MA04-21-A": {
        "pregunta_id": "P-MA04-21-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de horas y minutos",
        "orientacion": (
            "Convierte primero 1 hora a minutos y luego agrega los 25 minutos "
            "adicionales."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar la duración en una tabla de partes ayuda a recordar que "
            "1 hora equivale a 60 minutos (y no a 100)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Tramo", "Duración original", "En minutos"],
            "filas": [
                ["Horas", "1 hora", "60 min"],
                ["Minutos extra", "25 minutos", "25 min"],
            ],
        },
    },
    "P-MA06-16-A": {
        "pregunta_id": "P-MA06-16-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Ángulos complementarios (suman 90°)",
        "orientacion": (
            "Ambos ángulos forman juntos un ángulo recto de 90°. Observa el "
            "ángulo conocido de 35° y el ángulo que falta (?)."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la partición de un ángulo recto en dos sectores da "
            "significado visual inmediato a la relación de complementariedad."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "angulo_complementario",
            "angulo_conocido": "35°",
            "angulo_incognita": "?",
        },
    },
    "P-MA08-11-B": {
        "pregunta_id": "P-MA08-11-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cilindro con radio basal y altura",
        "orientacion": (
            "Identifica el radio de la base circular (5 cm) y la altura del "
            "cilindro (10 cm) para calcular su volumen."
        ),
        "fundamentacion_pedagogica": (
            "Rotular radio y altura sobre el cuerpo cilíndrico previene "
            "confundir radio con diámetro al aplicar la fórmula de volumen."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cilindro",
            "radio": "5 cm",
            "altura": "10 cm",
        },
    },
    "P-MA02-20-A": {
        "pregunta_id": "P-MA02-20-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de resultados de lanzamientos",
        "orientacion": (
            "Observa cuántas veces salió Cara y cuántas veces salió Sello "
            "para hallar el total de lanzamientos."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los dos registros en una tabla simple facilita sumar "
            "las frecuencias parciales en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Resultado", "Veces"],
            "filas": [
                ["Cara", "7"],
                ["Sello", "5"],
                ["Total", "?"],
            ],
        },
    },
    "P-MA04-26-A": {
        "pregunta_id": "P-MA04-26-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de frecuencias de la ruleta",
        "orientacion": (
            "En total hubo 24 giros. Suma las veces de Rojo, Azul y Verde "
            "para descubrir cuántas faltan para completar 24."
        ),
        "fundamentacion_pedagogica": (
            "Presentar los datos y el total en tabla de frecuencias visibiliza "
            "la relación parte-todo del experimento aleatorio."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Color", "Frecuencia"],
            "filas": [
                ["Rojo", "7"],
                ["Azul", "5"],
                ["Verde", "8"],
                ["Amarillo", "?"],
                ["Total de giros", "24"],
            ],
        },
    },
    "P-MA07-15-A": {
        "pregunta_id": "P-MA07-15-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Proporción en muestra aleatoria",
        "orientacion": (
            "Relaciona los 15 estudiantes que usan bicicleta con el total de "
            "50 estudiantes de la muestra para expresarlo sobre 100."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la muestra (15 de 50) junto a la escala porcentual (sobre "
            "100) facilita la estimación proporcional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Categoría", "Muestra", "Porcentaje estimado"],
            "filas": [
                ["Usan bicicleta", "15", "? %"],
                ["Total muestra", "50", "100 %"],
            ],
        },
    },
    # =========================================================================
    # SUBLOTE 3.3 (20 implementados + 4 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA01-02-A": {
        "pregunta_id": "P-MA01-02-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Fila ordenada desde la puerta",
        "orientacion": (
            "Cuenta el orden desde la puerta (izquierda a derecha) para indicar "
            "el número ordinal que ocupa Sofía."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar la fila de nombres en tarjetas ordenadas apoya la "
            "lectura de posición ordinal sin escribir los números ordinales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Puerta", "Ana", "Luis", "Sofía", "Pedro", "Tomás"],
            "mostrar_arcos": False,
        },
    },
    "P-MA02-07-A": {
        "pregunta_id": "P-MA02-07-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Valor posicional en el número 84",
        "orientacion": (
            "Observa en qué columna está ubicado el dígito 8 dentro de 84 "
            "para determinar cuántas unidades representa."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar las cifras en la tabla Decenas-Unidades apoya distinguir "
            "valor posicional del valor facial del dígito 8."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Decenas (D)", "Unidades (U)"],
            "filas": [["8", "4"]],
            "columna_destacada": 0,
        },
    },
    "P-MA07-01-B": {
        "pregunta_id": "P-MA07-01-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Descenso de temperatura en la recta",
        "orientacion": (
            "Parte en 6 °C, usa el 0 °C como referencia y desplázate 14 °C "
            "hacia la izquierda (bajar temperatura)."
        ),
        "fundamentacion_pedagogica": (
            "La recta con inicio en 6 y referencia en 0 apoya el paso por cero "
            "hacia temperaturas negativas sin marcar el resultado final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": -12,
            "max": 10,
            "paso_marcas": 2,
            "marcas_etiquetadas": [-12, -10, -6, -4, -2, 0, 2, 4, 6, 8, 10],
            "marcas_ocultas": [-8],
            "punto_inicio": 6,
            "referencia_cero": True,
            "direccion_flecha": {
                "desde": 6,
                "sentido": "izquierda",
                "etiqueta": "← Baja 14 °C",
            },
        },
    },
    "P-MA03-11-B": {
        "pregunta_id": "P-MA03-11-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Comparación de fracciones de igual denominador",
        "orientacion": (
            "Compara el largo pintado en ambas barras del mismo entero para "
            "decidir qué fracción representa una parte mayor."
        ),
        "fundamentacion_pedagogica": (
            "Las barras alineadas de igual tamaño hacen evidente la relación "
            "de orden entre fracciones con igual denominador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "1/4", "partes_totales": 4, "partes_pintadas": 1, "color": "#2563eb"},
                {"etiqueta": "3/4", "partes_totales": 4, "partes_pintadas": 3, "color": "#059669"},
            ],
        },
    },
    "P-MA05-12-A": {
        "pregunta_id": "P-MA05-12-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Alineación decimal hasta milésimos",
        "orientacion": (
            "Alinea las comas decimales de 3,4 y 0,125 completando ceros en "
            "centésimos y milésimos antes de sumar."
        ),
        "fundamentacion_pedagogica": (
            "La tabla posicional decimal organiza las cifras por orden de "
            "magnitud sin realizar la adición por el estudiante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["U", ",", "d", "c", "m"],
            "filas": [
                ["3", ",", "4", "0", "0"],
                ["0", ",", "1", "2", "5"],
            ],
        },
    },
    "P-MA06-08-A": {
        "pregunta_id": "P-MA06-08-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Comparación de tazas de harina en cuartos",
        "orientacion": (
            "Observa cuánto requiere la receta (2 1/2 = 2 enteros y 2/4) y "
            "cuánto ya se agregó (1 entero y 3/4) para hallar lo que falta."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar ambas cantidades en cuartos facilita el canje de 1 entero "
            "en 4 cuartos al restar números mixtos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Necesita: 2 enteros", "partes_totales": 4, "partes_pintadas": 4, "color": "#2563eb"},
                {"etiqueta": "+ 1/2 taza", "partes_totales": 4, "partes_pintadas": 2, "color": "#2563eb"},
                {"etiqueta": "Agregó: 1 entero", "partes_totales": 4, "partes_pintadas": 4, "color": "#059669"},
                {"etiqueta": "+ 3/4 taza", "partes_totales": 4, "partes_pintadas": 3, "color": "#059669"},
            ],
        },
    },
    "P-MA08-03-A": {
        "pregunta_id": "P-MA08-03-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Factores repetidos de base 2",
        "orientacion": (
            "Observa cuántos factores 2 aparecen en total al multiplicar "
            "2² (dos factores) por 2³ (tres factores)."
        ),
        "fundamentacion_pedagogica": (
            "Desplegar las potencias como productos de igual base fundamenta "
            "la propiedad de suma de exponentes sin entregar el resultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["2² = 2 × 2", "×", "2³ = 2 × 2 × 2"],
            "mostrar_arcos": False,
        },
    },
    "P-MA02-13-B": {
        "pregunta_id": "P-MA02-13-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada: 9 + 6 = 10 + ?",
        "orientacion": (
            "Ambos platillos tienen el mismo total. Calcula primero 9 + 6 "
            "y luego descubre cuánto falta agregar a 10."
        ),
        "fundamentacion_pedagogica": (
            "La balanza refuerza el sentido relacional de igualdad entre dos "
            "expresiones aditivas en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloque_constante", "valor": "9 + 6", "etiqueta": "Platillo izquierdo"},
            "derecho": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "10 + ?", "etiqueta": "Platillo derecho"},
        },
    },
    "P-MA04-13-B": {
        "pregunta_id": "P-MA04-13-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla Entrada → Salida",
        "orientacion": (
            "Descubre qué operación constante relaciona cada Entrada con su "
            "Salida y aplícala a 31."
        ),
        "fundamentacion_pedagogica": (
            "Ordenar los pares conocidos en formato tabular facilita observar "
            "la regla aditiva constante entre filas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Entrada",
            "encabezado_salida": "Salida",
            "filas": [
                ["10", "17"],
                ["15", "22"],
                ["23", "30"],
                ["31", "?"],
            ],
        },
    },
    "P-MA08-10-A": {
        "pregunta_id": "P-MA08-10-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tarifa del taxi: f(x) = 300x + 500",
        "orientacion": (
            "Observa cómo aumenta el costo desde la bajada de bandera ($500) "
            "sumando $300 por cada kilómetro hasta llegar a 6 km."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de valores iniciales conecta el modelo afín con su "
            "interpretación contextual (cargo fijo más tasa por kilómetro)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Kilómetros (x)",
            "encabezado_salida": "Costo ($)",
            "filas": [
                ["0", "500"],
                ["1", "800"],
                ["2", "1 100"],
                ["6", "?"],
            ],
        },
    },
    "P-MA03-14-B": {
        "pregunta_id": "P-MA03-14-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Salto de la rana en cuadrícula",
        "orientacion": (
            "Ubica la posición inicial en C2 y avanza 1 casilla hacia arriba "
            "(Norte) para leer la nueva coordenada."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar la casilla inicial C2 en la cuadrícula apoya el "
            "desplazamiento vertical sin señalar la casilla destino."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_letras",
            "columnas": ["A", "B", "C", "D"],
            "filas": [1, 2, 3, 4],
            "marcador": {"col": "C", "fila": 2, "simbolo": "estrella"},
            "indicador_norte": True,
        },
    },
    "P-MA04-16-A": {
        "pregunta_id": "P-MA04-16-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuerpo 3D: cilindro parado",
        "orientacion": (
            "Observa la cara superior del cilindro e imagina qué figura 2D "
            "verías si lo miras exactamente desde arriba."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el cilindro en perspectiva apoya la proyección de vista "
            "superior sin escribir el nombre de la figura plana."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cilindro",
            "radio": "cara superior",
            "altura": "vista lateral",
        },
    },
    "P-MA07-14-B": {
        "pregunta_id": "P-MA07-14-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Desplazamiento desde P(1, 4) hasta Q(-2, 6)",
        "orientacion": (
            "Observa la ubicación inicial P(1, 4) y calcula cuántas unidades "
            "debes moverte en X y en Y para llegar a Q(-2, 6)."
        ),
        "fundamentacion_pedagogica": (
            "Graficar el plano cartesiano con el punto de partida apoya el "
            "cálculo de componentes con signo del vector desplazamiento."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -5,
            "max": 7,
            "punto": {"x": 1, "y": 4, "etiqueta": "P(1, 4)"},
            "leyenda": "Destino: Q(-2, 6) · Busca el vector (Δx, Δy)",
        },
    },
    "P-MA01-16-A": {
        "pregunta_id": "P-MA01-16-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Comparación de aplausos medidos",
        "orientacion": (
            "Compara la cantidad de aplausos registrados en cada actividad "
            "para saber cuál duró más tiempo."
        ),
        "fundamentacion_pedagogica": (
            "Representar los 12 y 8 aplausos en filas alineadas facilita la "
            "comparación de duración con unidades no estandarizadas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Lavarse las manos (12)", "cantidad": 12, "color": "#2563eb"},
                {"etiqueta": "Atarse un zapato (8)", "cantidad": 8, "color": "#059669"},
            ],
        },
    },
    "P-MA05-20-A": {
        "pregunta_id": "P-MA05-20-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Conversión de kilómetros y metros",
        "orientacion": (
            "Usa la equivalencia 1 km = 1 000 m para convertir los 3 km a "
            "metros y luego suma los 250 m."
        ),
        "fundamentacion_pedagogica": (
            "Separar los dos tramos en tabla de unidades organiza la conversión "
            "de medidas compuestas sin realizar la suma."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Tramo", "Medida original", "En metros"],
            "filas": [
                ["Kilómetros", "3 km", "? m"],
                ["Metros", "250 m", "250 m"],
            ],
            "leyenda": "Referencia: 1 kilómetro = 1 000 metros",
        },
    },
    "P-MA06-18-A": {
        "pregunta_id": "P-MA06-18-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cubo con aristas de 4 cm",
        "orientacion": (
            "Recuerda que el cubo tiene 6 caras cuadradas congruentes de "
            "4 cm × 4 cm."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el cuerpo 3D con la medida de su arista refuerza el "
            "cálculo de área de superficie total a partir de sus 6 caras."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "4 cm",
        },
    },
    "P-MA07-11-B": {
        "pregunta_id": "P-MA07-11-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Círculo de radio 3 cm",
        "orientacion": (
            "Identifica el radio (r = 3 cm) desde el centro hasta el borde "
            "para calcular el área del círculo usando π ≈ 3,14."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el radio marcado sobre el círculo evita confundirlo con "
            "el diámetro al aplicar la fórmula de área."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "circulo_diametro",
            "diametro": "r = 3 cm",
        },
    },
    "P-MA02-22-B": {
        "pregunta_id": "P-MA02-22-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Pictograma de ventas de helados",
        "orientacion": (
            "Fíjate en los dibujos del domingo y recuerda que cada dibujo "
            "representa 5 helados vendidos."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar las dos filas de íconos junto a la escala 1 = 5 apoya "
            "la lectura multiplicativa del pictograma en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "pictograma",
            "icono": "boleto",
            "valor_icono": 5,
            "leyenda": "Clave: 1 dibujo = 5 helados",
            "filas": [
                {"etiqueta": "Sábado", "cantidad": 3, "color": "#2563eb"},
                {"etiqueta": "Domingo", "cantidad": 5, "color": "#059669"},
            ],
        },
    },
    "P-MA03-26-A": {
        "pregunta_id": "P-MA03-26-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Diagrama de puntos: cantidad de hermanos",
        "orientacion": (
            "Cada punto representa a un amigo encuestado. Cuenta todos los "
            "puntos sobre 0, 1, 2 y 3."
        ),
        "fundamentacion_pedagogica": (
            "Graficar los puntos exactamente como describe el enunciado "
            "evita confundir el valor del eje con la cantidad de personas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "puntos",
            "eje_min": 0,
            "eje_max": 3,
            "series": [
                {
                    "etiqueta": "Cantidad de hermanos",
                    "datos": [0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 3],
                    "color": "#2563eb",
                }
            ],
        },
    },
    "P-MA05-25-A": {
        "pregunta_id": "P-MA05-25-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Ruleta dividida en 8 sectores iguales",
        "orientacion": (
            "Observa el tamaño de cada zona de color en la ruleta de 8 "
            "sectores iguales para comparar sus posibilidades."
        ),
        "fundamentacion_pedagogica": (
            "Representar proporcionalmente los sectores de la ruleta concreta "
            "la comparación cualitativa de probabilidades en 5.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "circular",
            "total_etiqueta": "Total: 8 sectores iguales",
            "sectores": [
                {"etiqueta": "Sectores verdes (5/8)", "porcentaje": 62.5, "color": "#16a34a"},
                {"etiqueta": "Sectores amarillos (2/8)", "porcentaje": 25, "color": "#eab308"},
                {"etiqueta": "Sector rojo (1/8)", "porcentaje": 12.5, "color": "#dc2626"},
            ],
        },
    },
    # =========================================================================
    # SUBLOTE 3.4 (17 implementados + 7 no requiere apoyo = 24 preguntas)
    # =========================================================================
    "P-MA01-07-A": {
        "pregunta_id": "P-MA01-07-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Marco de 10 para completar la decena (8 + 5)",
        "orientacion": (
            "El marco tiene 8 fichas. Observa cuántas de las 5 fichas que "
            "sumas se necesitan para llenar el 10 y cuántas quedan fuera."
        ),
        "fundamentacion_pedagogica": (
            "El marco de 10 apoya la estrategia de completar la decena sin "
            "mostrar el total final de 8 + 5."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "marco_diez",
            "total": 10,
            "llenos": 8,
            "color": "#2563eb",
            "leyenda": "8 fichas en el marco de 10 · Sumar 5 fichas más",
        },
    },
    "P-MA03-06-A": {
        "pregunta_id": "P-MA03-06-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Alineación posicional para sumar 247 + 138",
        "orientacion": (
            "Suma columna por columna comenzando desde las unidades (U) y "
            "recuerda canjear cuando una columna llega a 10 o más."
        ),
        "fundamentacion_pedagogica": (
            "Ordenar los sumandos en columnas C-D-U brinda apoyo de acceso "
            "estructural al algoritmo de adición con reserva."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["2", "4", "7"],
                ["1", "3", "8"],
            ],
        },
    },
    "P-MA04-08-B": {
        "pregunta_id": "P-MA04-08-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Comparación de fracciones unitarias (1/2 vs 1/5)",
        "orientacion": (
            "Compara el tamaño de una parte cuando el mismo entero se divide "
            "en 2 partes iguales frente a cuando se divide en 5 partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Las barras de igual longitud muestran por qué un denominador menor "
            "genera partes más grandes en fracciones unitarias."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "1/2", "partes_totales": 2, "partes_pintadas": 1, "color": "#2563eb"},
                {"etiqueta": "1/5", "partes_totales": 5, "partes_pintadas": 1, "color": "#059669"},
            ],
        },
    },
    "P-MA05-13-A": {
        "pregunta_id": "P-MA05-13-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barras para sumar 1/2 y 1/6 de litro",
        "orientacion": (
            "Usa la barra de referencia en sextos para expresar 1/2 en sextos "
            "y luego juntarlo con 1/6."
        ),
        "fundamentacion_pedagogica": (
            "Alinear medios y sextos facilita reconocer la equivalencia antes "
            "de resolver la adición de fracciones heterogéneas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "Mañana (1/2)", "partes_totales": 2, "partes_pintadas": 1, "color": "#2563eb"},
                {"etiqueta": "Tarde (1/6)", "partes_totales": 6, "partes_pintadas": 1, "color": "#059669"},
                {"etiqueta": "Referencia en sextos", "partes_totales": 6, "partes_pintadas": 0, "color": "#94a3b8"},
            ],
        },
    },
    "P-MA07-05-A": {
        "pregunta_id": "P-MA07-05-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Desglose de potencias de base 10",
        "orientacion": (
            "Calcula por separado el valor de 10³ y el valor de 10⁰ (recuerda "
            "la propiedad de exponente cero) y luego súmalos."
        ),
        "fundamentacion_pedagogica": (
            "Separar ambos términos en una tabla ayuda a evitar el error "
            "frecuente de evaluar 10⁰ como 0 o como 10."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Potencia", "Desarrollo", "Valor"],
            "filas": [
                ["10³", "10 × 10 × 10", "?"],
                ["10⁰", "Exponente cero", "?"],
            ],
        },
    },
    "P-MA03-13-B": {
        "pregunta_id": "P-MA03-13-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada: 10 - □ = 4",
        "orientacion": (
            "Ambos lados valen lo mismo. Descubre qué número hay que quitarle "
            "a 10 para quedar con 4."
        ),
        "fundamentacion_pedagogica": (
            "Presentar la ecuación sustractiva en equilibrio refuerza la "
            "relación inversa entre suma y resta en 3.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "10 - □", "etiqueta": "10 - □"},
            "derecho": {"tipo": "bloque_constante", "valor": "4", "etiqueta": "4"},
        },
    },
    "P-MA06-11-B": {
        "pregunta_id": "P-MA06-11-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para 3x + 4 = 19",
        "orientacion": (
            "A la izquierda hay 3 bloques de x junto con 4, y a la derecha 19. "
            "Quita primero 4 en ambos lados y luego reparte en 3 partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 3x + 4 = 19 en equilibrio organiza los dos pasos de "
            "despeje de la ecuación lineal."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "3x + 4", "etiqueta": "3 bloques x + 4"},
            "derecho": {"tipo": "bloque_constante", "valor": "19", "etiqueta": "Total: 19"},
        },
    },
    "P-MA07-07-A": {
        "pregunta_id": "P-MA07-07-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Agrupación de términos semejantes",
        "orientacion": (
            "Opera por separado los coeficientes de la columna con x y los "
            "coeficientes de la columna con y."
        ),
        "fundamentacion_pedagogica": (
            "Clasificar los términos por parte literal en una tabla previene "
            "sumar coeficientes de variables distintas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Términos con x", "Términos con y"],
            "filas": [
                ["5x", "+3y"],
                ["-2x", "+4y"],
            ],
        },
    },
    "P-MA08-06-A": {
        "pregunta_id": "P-MA08-06-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tres grupos iguales de (2x + 5)",
        "orientacion": (
            "Multiplicar 3(2x + 5) equivale a repetir 3 veces el binomio "
            "(2x + 5). Junta los términos con x y los términos numéricos."
        ),
        "fundamentacion_pedagogica": (
            "Representar 3(2x + 5) como tres bloques idénticos da sentido "
            "concreto a la propiedad distributiva y evita omitir el segundo término."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["2x + 5", "2x + 5", "2x + 5"],
            "mostrar_arcos": False,
        },
    },
    "P-MA04-15-B": {
        "pregunta_id": "P-MA04-15-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Distancia horizontal en cuadrícula (B2 a D2)",
        "orientacion": (
            "Parte en el hospital (B2) y cuenta cuántas casillas hacia la "
            "derecha (Este) necesitas para llegar a la biblioteca en D2."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar el punto de inicio B2 en la cuadrícula A–E × 1–5 facilita "
            "contar el desplazamiento horizontal hasta D2."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_letras",
            "columnas": ["A", "B", "C", "D", "E"],
            "filas": [1, 2, 3, 4, 5],
            "marcador": {"col": "B", "fila": 2, "simbolo": "escuela"},
            "indicador_norte": True,
        },
    },
    "P-MA06-13-B": {
        "pregunta_id": "P-MA06-13-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Paralelepípedo recto de 5 × 3 × 2 cm",
        "orientacion": (
            "Recuerda que un paralelepípedo tiene 3 pares de caras rectangulares "
            "opuestas iguales (arriba/abajo, frente/atrás, izquierda/derecha)."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar las tres aristas rotuladas ayuda a identificar los "
            "tres pares de caras al calcular el área de superficie total."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "paralelepipedo",
            "largo": "5 cm",
            "ancho": "3 cm",
            "alto": "2 cm",
        },
    },
    "P-MA08-13-B": {
        "pregunta_id": "P-MA08-13-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Rotación de 180° respecto del origen",
        "orientacion": (
            "Observa el punto A(2, 5) en el primer cuadrante. Una rotación de "
            "180° alrededor del origen (0, 0) lleva el punto al cuadrante opuesto."
        ),
        "fundamentacion_pedagogica": (
            "Graficar A(2, 5) en los cuatro cuadrantes apoya la visualización "
            "del giro de media vuelta alrededor del origen sin dibujar A'."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -6,
            "max": 6,
            "punto": {"x": 2, "y": 5, "etiqueta": "A(2, 5)"},
            "leyenda": "Centro de rotación: origen (0, 0) · Ángulo: 180°",
        },
    },
    "P-MA03-22-A": {
        "pregunta_id": "P-MA03-22-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Medio kilogramo en gramos",
        "orientacion": (
            "La barra completa representa 1 kilogramo (1 000 gramos) dividida "
            "en 2 mitades iguales. Calcula cuántos gramos vale una mitad."
        ),
        "fundamentacion_pedagogica": (
            "Conectar 1 kg = 1 000 g con una barra partida en dos mitades "
            "iguales facilita calcular 1/2 kg sin exponer la respuesta."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 2,
            "partes_pintadas": 1,
            "color": "#059669",
            "leyenda": "Barra completa = 1 kg (1 000 g)",
        },
    },
    "P-MA04-24-A": {
        "pregunta_id": "P-MA04-24-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Caja formada por pisos de cubitos",
        "orientacion": (
            "Calcula primero cuántos cubitos hay en 1 piso (3 filas de 4) "
            "y luego considera los 2 pisos iguales."
        ),
        "fundamentacion_pedagogica": (
            "Asociar los pisos, filas y cubitos con las tres dimensiones de "
            "un prisma rectangular apoya la noción de volumen en 4.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "paralelepipedo",
            "largo": "4 cubitos",
            "ancho": "3 filas",
            "alto": "2 pisos",
        },
    },
    "P-MA01-19-B": {
        "pregunta_id": "P-MA01-19-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Bloques de votación por color",
        "orientacion": (
            "Observa los 5 bloques de Rojo y los 3 bloques de Azul para contar "
            "el total de votos registrados."
        ),
        "fundamentacion_pedagogica": (
            "Representar los votos con filas de fichas concretas apoya el "
            "conteo total en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Rojo (5)", "cantidad": 5, "color": "#dc2626"},
                {"etiqueta": "Azul (3)", "cantidad": 3, "color": "#2563eb"},
            ],
        },
    },
    "P-MA02-21-B": {
        "pregunta_id": "P-MA02-21-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico incompleto de 10 lanzamientos",
        "orientacion": (
            "En total hubo 10 lanzamientos. La barra de Cara llega hasta 6; "
            "determina hasta qué valor debe subir la barra de Sello."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la barra conocida sobre el eje de 0 a 10 ayuda a "
            "visualizar el complemento hasta el total sin dibujar la barra faltante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 10,
            "paso_eje": 2,
            "etiqueta_y": "Veces",
            "barras": [
                {"etiqueta": "Cara (6)", "valor": 6, "color": "#2563eb"},
                {"etiqueta": "Sello (?)", "valor": 0, "color": "#cbd5e1"},
            ],
        },
    },
    "P-MA07-19-A": {
        "pregunta_id": "P-MA07-19-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Espacio muestral de un dado común",
        "orientacion": (
            "Observa los 6 resultados posibles del dado. Identifica cuántos "
            "son menores o iguales que 2 sobre el total de 6 caras y simplifica."
        ),
        "fundamentacion_pedagogica": (
            "Listar las 6 caras equiprobables apoya la regla de Laplace "
            "(casos favorables / casos totales) sin revelar la fracción final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["1", "2", "3", "4", "5", "6"],
            "mostrar_arcos": False,
        },
    },
}

SIN_APOYO_FASE_13: dict[str, dict] = {
    # Sublote 3.1 (3 no requiere apoyo)
    "P-MA01-03-A": {
        "pregunta_id": "P-MA01-03-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la escritura simbólica en cifras de un número dado en palabras "
            "('diecisiete'); un apoyo numérico concreto cambiaría la habilidad a conteo."
        ),
    },
    "P-MA02-14-A": {
        "pregunta_id": "P-MA02-14-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión literal de ubicación relativa izquierda/derecha en "
            "una fila de tres casas; dibujarlas en orden mostraría directamente la respuesta."
        ),
    },
    "P-MA05-19-A": {
        "pregunta_id": "P-MA05-19-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa criterio conceptual para seleccionar la unidad de longitud adecuada "
            "(m, cm o mm) para un referente cotidiano; no requiere esquema gráfico."
        ),
    },
    # Sublote 3.2 (3 no requiere apoyo)
    "P-MA03-02-A": {
        "pregunta_id": "P-MA03-02-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la escritura simbólica de un número dictado en palabras "
            "('quinientos ocho'), incluyendo el cero intermedio; un apoyo numérico filtraría la cifra."
        ),
    },
    "P-MA07-12-A": {
        "pregunta_id": "P-MA07-12-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa el reconocimiento del término geométrico (altura, bisectriz o mediana) "
            "a partir de su definición verbal explícita; no requiere representación adicional."
        ),
    },
    "P-MA08-15-B": {
        "pregunta_id": "P-MA08-15-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual directa de la distribución por cuartiles "
            "(Q1 a Q3); rotular los porcentajes en un diagrama de cajón revelaría la respuesta."
        ),
    },
    # Sublote 3.3 (4 no requiere apoyo)
    "P-MA04-01-A": {
        "pregunta_id": "P-MA04-01-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la escritura en cifras de un número dado en palabras "
            "('cinco mil cuarenta y siete') con cero en centenas; un apoyo posicional filtraría las cifras."
        ),
    },
    "P-MA06-10-A": {
        "pregunta_id": "P-MA06-10-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa traducción directa desde lenguaje verbal ('el doble de un número x, "
            "aumentado en 5') a lenguaje algebraico; un esquema simbólico anticiparía la respuesta."
        ),
    },
    "P-MA01-15-A": {
        "pregunta_id": "P-MA01-15-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa reconocimiento conceptual básico de línea recta vs curva sobre un "
            "referente cotidiano conocido (moneda); no requiere representación adicional."
        ),
    },
    "P-MA08-16-B": {
        "pregunta_id": "P-MA08-16-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa criterio conceptual para elegir el gráfico adecuado (línea vs circular) "
            "según el tipo de variable temporal; mostrar el gráfico elegido revelaría la respuesta."
        ),
    },
    # Sublote 3.4 (7 no requiere apoyo)
    "P-MA02-08-A": {
        "pregunta_id": "P-MA02-08-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual del cero como elemento neutro en la sustracción "
            "(37 - 0); un esquema gráfico sería redundante respecto del enunciado concreto."
        ),
    },
    "P-MA05-05-A": {
        "pregunta_id": "P-MA05-05-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa estrictamente la prioridad de operaciones en 6 + 4 × 3; agregar "
            "paréntesis o bloques agrupados alteraría la validez diagnóstica al revelar qué operar primero."
        ),
    },
    "P-MA08-02-A": {
        "pregunta_id": "P-MA08-02-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo simbólico directo de multiplicación de racionales con signo "
            "((-2/3) × (3/5)); una representación pictórica de área no modela naturalmente el signo negativo."
        ),
    },
    "P-MA02-16-A": {
        "pregunta_id": "P-MA02-16-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa reconocimiento del nombre de un cuerpo 3D (cono) a partir de sus "
            "atributos verbales; mostrar el cuerpo dibujado revelaría directamente la respuesta."
        ),
    },
    "P-MA01-18-A": {
        "pregunta_id": "P-MA01-18-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa inferencia transitiva de longitudes a partir de comparaciones verbales "
            "(rojo > azul > verde); dibujar los tres lápices a escala sustituiría la inferencia por lectura visual."
        ),
    },
    "P-MA06-15-A": {
        "pregunta_id": "P-MA06-15-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa clasificación conceptual directa de un ángulo de 135° según su medida "
            "en grados; no requiere esquema gráfico adicional."
        ),
    },
    "P-MA05-24-A": {
        "pregunta_id": "P-MA05-24-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual directa de evento imposible (obtener 7 en un dado "
            "del 1 al 6); no requiere representación gráfica adicional."
        ),
    },
}
