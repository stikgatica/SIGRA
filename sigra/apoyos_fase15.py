"""Catálogo de cierre de apoyos pedagógicos inclusivos — Fase 1.5 (100 preguntas).

Completa la revisión del 100 % del banco original de SIGRA (364 preguntas) en
cuatro sublotes de 25 preguntas (Sublotes 5.1 a 5.4), reutilizando los 10
componentes existentes y registrando con fundamento toda pregunta que no
requiera apoyo visual.
"""

from __future__ import annotations

APOYOS_FASE_15: dict[str, dict] = {
    # =========================================================================
    # SUBLOTE 5.1 (18 implementados + 7 no requiere apoyo = 25 preguntas)
    # =========================================================================
    "P-MA01-01-B": {
        "pregunta_id": "P-MA01-01-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Conteo hacia atrás de 2 en 2",
        "orientacion": (
            "Observa los saltos hacia atrás desde 14 hasta 10 y continúa un "
            "salto más de 2 en 2 hacia la izquierda."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica con saltos descendentes de -2 apoya el conteo "
            "regresivo en 1.º básico sin mostrar el número destino."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 6,
            "max": 16,
            "paso_marcas": 2,
            "marcas_etiquetadas": [6, 10, 12, 14, 16],
            "marcas_ocultas": [8],
            "saltos": [
                {"desde": 14, "hasta": 12, "etiqueta": "-2"},
                {"desde": 12, "hasta": 10, "etiqueta": "-2"},
            ],
            "salto_incognita": {
                "desde": 10,
                "hasta": 8,
                "etiqueta": "-2",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA01-02-B": {
        "pregunta_id": "P-MA01-02-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Secuencia de lugares ordinales",
        "orientacion": (
            "Sigue el orden de llegada desde 1º hasta 5º para indicar el "
            "lugar ordinal que viene inmediatamente después."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la secuencia ordinal ordenada hasta el 5º lugar apoya "
            "identificar el sucesor ordinal sin revelarlo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["1º", "2º", "3º", "4º", "5º", "?"],
            "mostrar_arcos": False,
        },
    },
    "P-MA01-03-B": {
        "pregunta_id": "P-MA01-03-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "1 fila de 10 y 4 sueltas",
        "orientacion": (
            "Observa la barra de 10 manzanas (1 decena) junto a las 4 sueltas "
            "para escribir el número total."
        ),
        "fundamentacion_pedagogica": (
            "Asociar la fila de 10 y las 4 unidades con bloques base 10 apoya "
            "la comprensión de la decena en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "1 fila de 10 y 4 sueltas", "decenas": 1, "unidades": 4, "color": "#dc2626"}
            ],
        },
    },
    "P-MA01-04-B": {
        "pregunta_id": "P-MA01-04-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Orden de 18, 7 y 13 en la recta",
        "orientacion": (
            "Ubica los números 7, 13 y 18 en la recta numérica: el que está "
            "más a la izquierda es el menor."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica ofrece un apoyo visual de orden creciente para "
            "identificar el menor número hasta 20."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 6,
            "max": 19,
            "paso_marcas": 1,
            "marcas_etiquetadas": [6, 7, 10, 13, 15, 18, 19],
            "marcas_ocultas": [],
        },
    },
    "P-MA01-05-B": {
        "pregunta_id": "P-MA01-05-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Referente de 10 dulces en la primera bolsa",
        "orientacion": (
            "Observa las 10 fichas de la primera bolsa. La segunda tiene casi "
            "la misma cantidad, solo un poco menos (elige entre 2, 8 o 16)."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el referente concreto de 10 apoya la estimación de una "
            "cantidad ligeramente menor sin dibujarla."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "marco_diez",
            "total": 10,
            "llenos": 10,
            "color": "#2563eb",
            "leyenda": "Primera bolsa: 10 dulces (referente)",
        },
    },
    "P-MA01-06-B": {
        "pregunta_id": "P-MA01-06-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Descomposición de 14 en 10 y unidades",
        "orientacion": (
            "Observa la barra de 10 (decena) y cuenta los cubitos sueltos "
            "que completan el número 14."
        ),
        "fundamentacion_pedagogica": (
            "El material multibase hace visible la descomposición canónica "
            "14 = 10 + ___ en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Número 14", "decenas": 1, "unidades": 4, "color": "#2563eb"}
            ],
        },
    },
    "P-MA01-08-B": {
        "pregunta_id": "P-MA01-08-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Decena y unidades sueltas en 15",
        "orientacion": (
            "Observa el número 15 formado por 1 decena y sus unidades sueltas."
        ),
        "fundamentacion_pedagogica": (
            "Separar visualmente la barra de decena de los cubitos sueltos "
            "refuerza el valor posicional de números entre 11 y 19."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Número 15", "decenas": 1, "unidades": 5, "color": "#059669"}
            ],
        },
    },
    "P-MA01-09-B": {
        "pregunta_id": "P-MA01-09-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Pájaros en el árbol: quitar 6 de 15",
        "orientacion": (
            "Compara los 15 pájaros que había inicialmente con los 6 que "
            "volaron para hallar cuántos quedaron."
        ),
        "fundamentacion_pedagogica": (
            "Alinear ambas cantidades en fichas concretas apoya la sustracción "
            "como acción de quitar o comparar en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Había (15)", "cantidad": 15, "color": "#2563eb"},
                {"etiqueta": "Volaron (6)", "cantidad": 6, "color": "#dc2626"},
            ],
        },
    },
    "P-MA01-10-B": {
        "pregunta_id": "P-MA01-10-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Ida y vuelta entre suma y resta",
        "orientacion": (
            "Observa el camino de ida (+5) y el camino inverso (-5) sobre el "
            "mismo número."
        ),
        "fundamentacion_pedagogica": (
            "Representar la reversibilidad aditiva en tarjetas consecutivas "
            "hace explícito que restar 5 deshace sumar 5."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Inicio: 9", "+5 → 14", "-5 → ?"],
            "mostrar_arcos": False,
        },
    },
    "P-MA01-16-B": {
        "pregunta_id": "P-MA01-16-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Comparación de pasos contados",
        "orientacion": (
            "Compara la cantidad de pasos que tomó cada actividad para "
            "identificar cuál duró menos tiempo."
        ),
        "fundamentacion_pedagogica": (
            "Alinear los 5 y 9 pasos en filas concretas facilita comparar "
            "duraciones con unidades no estandarizadas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Cruzar la sala (5)", "cantidad": 5, "color": "#2563eb"},
                {"etiqueta": "Escribir nombre (9)", "cantidad": 9, "color": "#059669"},
            ],
        },
    },
    "P-MA01-18-B": {
        "pregunta_id": "P-MA01-18-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Comparación de longitudes en clips",
        "orientacion": (
            "Compara los 4 clips de la cinta amarilla con los 7 clips de la "
            "cinta celeste alineados desde el mismo inicio."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar ambas cintas en unidades iguales (clips) apoya la "
            "comparación directa de longitudes en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Cinta amarilla (4)", "cantidad": 4, "color": "#eab308"},
                {"etiqueta": "Cinta celeste (7)", "cantidad": 7, "color": "#0284c7"},
            ],
        },
    },
    "P-MA01-20-B": {
        "pregunta_id": "P-MA01-20-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Pictograma de deportes favoritos",
        "orientacion": (
            "Compara la cantidad de dibujos en cada deporte para encontrar "
            "el que tuvo menos preferencias."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el pictograma con filas alineadas permite leer y "
            "comparar frecuencias en 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "pictograma",
            "icono": "libro",
            "valor_icono": 1,
            "leyenda": "Clave: 1 dibujo = 1 estudiante",
            "filas": [
                {"etiqueta": "Fútbol", "cantidad": 8, "color": "#2563eb"},
                {"etiqueta": "Natación", "cantidad": 5, "color": "#059669"},
                {"etiqueta": "Tenis", "cantidad": 2, "color": "#d97706"},
            ],
        },
    },
    "P-MA02-01-B": {
        "pregunta_id": "P-MA02-01-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Conteo hacia atrás de 100 en 100",
        "orientacion": (
            "Sigue los saltos descendentes de 100 en 100 desde 400 hasta 200 "
            "y determina el número que completa la secuencia."
        ),
        "fundamentacion_pedagogica": (
            "La recta de centenas con saltos de -100 apoya el conteo "
            "descendente en intervalos regulares sin mostrar el destino."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 0,
            "max": 400,
            "paso_marcas": 100,
            "marcas_etiquetadas": [0, 200, 300, 400],
            "marcas_ocultas": [100],
            "saltos": [
                {"desde": 400, "hasta": 300, "etiqueta": "-100"},
                {"desde": 300, "hasta": 200, "etiqueta": "-100"},
            ],
            "salto_incognita": {
                "desde": 200,
                "hasta": 100,
                "etiqueta": "-100",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA02-02-B": {
        "pregunta_id": "P-MA02-02-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "5 barras de 10 y 9 cubos sueltos",
        "orientacion": (
            "Observa las 5 decenas y las 9 unidades para escribir el número "
            "de dos cifras que representó Camila."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar exactamente 5 decenas y 9 unidades en bloques multibase "
            "conecta el material concreto con la notación posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Representación de Camila", "decenas": 5, "unidades": 9, "color": "#2563eb"}
            ],
        },
    },
    "P-MA02-03-B": {
        "pregunta_id": "P-MA02-03-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación de puntajes: 84, 48 y 79",
        "orientacion": (
            "Compara primero la columna de las Decenas (D) para identificar "
            "cuál puntaje es el menor."
        ),
        "fundamentacion_pedagogica": (
            "Ordenar las cifras en tabla D-U facilita comparar números de dos "
            "dígitos y evitar confusiones entre 84 y 48."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Decenas (D)", "Unidades (U)"],
            "filas": [
                ["8", "4"],
                ["4", "8"],
                ["7", "9"],
            ],
        },
    },
    "P-MA02-04-B": {
        "pregunta_id": "P-MA02-04-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "6 lápices de 10 fichas cada uno",
        "orientacion": (
            "Cada lápiz equivale a 10 fichas. Cuenta de 10 en 10 a lo largo "
            "de los 6 lápices para elegir la mejor estimación."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 6 referentes iguales de 10 fichas apoya la estimación "
            "multiplicativa por agrupamiento en decenas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["10", "10", "10", "10", "10", "10"],
            "mostrar_arcos": False,
        },
    },
    "P-MA02-05-B": {
        "pregunta_id": "P-MA02-05-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Descomposición no canónica de 54",
        "orientacion": (
            "54 tiene 5 decenas y 4 unidades. Si separas 4 decenas (40), "
            "observa cuántas decenas y unidades quedan en la otra parte."
        ),
        "fundamentacion_pedagogica": (
            "Representar 54 con bloques multibase apoya la descomposición "
            "flexible (40 + 14) más allá de la descomposición estándar."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "Total 54 (separar 4 decenas = 40)", "decenas": 5, "unidades": 4, "color": "#2563eb"}
            ],
        },
    },
    "P-MA02-07-B": {
        "pregunta_id": "P-MA02-07-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "6 grupos de diez y 2 sueltas",
        "orientacion": (
            "Observa las 6 decenas y las 2 unidades para escribir el número "
            "total obtenido."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 6 grupos de 10 y 2 unidades refuerza la correspondencia "
            "entre agrupamientos decimales y valor posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {"etiqueta": "6 grupos de diez y 2 sueltas", "decenas": 6, "unidades": 2, "color": "#059669"}
            ],
        },
    },
    # =========================================================================
    # SUBLOTE 5.2 (21 implementados + 4 no requiere apoyo = 25 preguntas)
    # =========================================================================
    "P-MA02-09-B": {
        "pregunta_id": "P-MA02-09-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Sustracción con decenas y unidades: 58 - 23",
        "orientacion": (
            "Compara las decenas y unidades de 58 con las 2 decenas y 3 "
            "unidades que regaló Martina para hallar cuántas quedaron."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 58 y 23 en bloques base 10 apoya la sustracción sin "
            "canje en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "-",
            "grupos": [
                {"etiqueta": "Reunió (58)", "decenas": 5, "unidades": 8, "color": "#2563eb"},
                {"etiqueta": "Regaló (23)", "decenas": 2, "unidades": 3, "color": "#dc2626"},
            ],
        },
    },
    "P-MA02-10-B": {
        "pregunta_id": "P-MA02-10-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Igualdad aditiva: 24 + ? = 39",
        "orientacion": (
            "Ambos lados valen lo mismo. Calcula cuánto falta agregar a 24 "
            "para completar 39."
        ),
        "fundamentacion_pedagogica": (
            "La balanza en equilibrio concretiza la búsqueda del sumando "
            "desconocido mediante la operación inversa."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "24 + ?", "etiqueta": "24 + ?"},
            "derecho": {"tipo": "bloque_constante", "valor": "39", "etiqueta": "39"},
        },
    },
    "P-MA02-11-B": {
        "pregunta_id": "P-MA02-11-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "6 paquetes de 2 galletas cada uno",
        "orientacion": (
            "Cuenta de 2 en 2 a lo largo de los 6 paquetes (filas) para "
            "hallar el total de galletas."
        ),
        "fundamentacion_pedagogica": (
            "El arreglo de 6 filas × 2 fichas conecta la suma repetida de 2 "
            "con la multiplicación inicial."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "matriz",
            "filas": 6,
            "columnas": 2,
            "etiqueta_filas": "6 paquetes",
            "etiqueta_columnas": "2 galletas",
            "color": "#d97706",
        },
    },
    "P-MA02-15-B": {
        "pregunta_id": "P-MA02-15-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Rectángulo para identificar sus vértices",
        "orientacion": (
            "Observa el rectángulo y cuenta todas las esquinas (vértices) "
            "donde se juntan dos lados."
        ),
        "fundamentacion_pedagogica": (
            "Presentar la figura limpia permite contar sus vértices sin "
            "numerarlos automáticamente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulo_cuadriculado",
            "columnas": 4,
            "filas": 2,
            "largo": "Largo",
            "ancho": "Ancho",
        },
    },
    "P-MA02-16-B": {
        "pregunta_id": "P-MA02-16-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Caja con 6 caras rectangulares planas",
        "orientacion": (
            "Observa la forma de esta caja de caras planas rectangulares "
            "que no rueda para elegir su nombre geométrico."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el cuerpo geométrico en perspectiva apoya asociar sus "
            "caras planas con el nombre correcto entre las dos opciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "paralelepipedo",
            "largo": "Largo",
            "ancho": "Ancho",
            "alto": "Alto",
        },
    },
    "P-MA02-17-B": {
        "pregunta_id": "P-MA02-17-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Días en 2 semanas completas",
        "orientacion": (
            "Recuerda que cada semana completa tiene 7 días. Junta los días "
            "de ambas semanas."
        ),
        "fundamentacion_pedagogica": (
            "Representar las dos semanas con su duración unitaria (7 días) "
            "facilita calcular el total por suma o doble."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Semana 1: 7 días", "+", "Semana 2: 7 días"],
            "mostrar_arcos": False,
        },
    },
    "P-MA02-18-B": {
        "pregunta_id": "P-MA02-18-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Reloj marcando el inicio a las 3:30",
        "orientacion": (
            "Parte desde las 3:30 en el reloj y avanza el minutero media "
            "vuelta (30 minutos) para ver a qué hora en punto llega."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el reloj en 3:30 apoya comprender que sumar media hora "
            "completa la hora siguiente."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "reloj_analogo",
            "hora": 3,
            "minutos": 30,
        },
    },
    "P-MA02-19-B": {
        "pregunta_id": "P-MA02-19-B",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Suma de longitudes: 15 cm + 12 cm",
        "orientacion": (
            "Junta las decenas y las unidades de ambas cintas (15 cm y 12 cm) "
            "para hallar la longitud total."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 15 y 12 en bloques base 10 apoya la adición de "
            "longitudes en centímetros en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "+",
            "grupos": [
                {"etiqueta": "Cinta 1 (15 cm)", "decenas": 1, "unidades": 5, "color": "#2563eb"},
                {"etiqueta": "Cinta 2 (12 cm)", "decenas": 1, "unidades": 2, "color": "#059669"},
            ],
        },
    },
    "P-MA02-20-B": {
        "pregunta_id": "P-MA02-20-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de conteo de lanzamientos de dado",
        "orientacion": (
            "Compara cuántas veces salió cada cara del dado para indicar "
            "qué número de cara apareció más veces."
        ),
        "fundamentacion_pedagogica": (
            "Separar la columna Cara del dado de la columna Veces evita "
            "confundir el número de la cara con su frecuencia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Cara del dado", "Veces que salió"],
            "filas": [
                ["Cara 1", "2 veces"],
                ["Cara 2", "4 veces"],
                ["Cara 6", "1 vez"],
            ],
        },
    },
    "P-MA03-02-B": {
        "pregunta_id": "P-MA03-02-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla posicional para placas, barras y cubos",
        "orientacion": (
            "Ubica las 3 placas de 100 (Centenas), 4 barras de 10 (Decenas) "
            "y 2 cubos sueltos (Unidades) para leer el número completo."
        ),
        "fundamentacion_pedagogica": (
            "Conectar el material multibase descrito con las columnas C-D-U "
            "refuerza la lectura de números hasta 1 000."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (100)", "Decenas (10)", "Unidades (1)"],
            "filas": [["3", "4", "2"]],
        },
    },
    "P-MA03-03-B": {
        "pregunta_id": "P-MA03-03-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Comparación posicional: 608, 680 y 618",
        "orientacion": (
            "Como los tres números tienen 6 centenas, compara la columna de "
            "las Decenas (D) para identificar el menor."
        ),
        "fundamentacion_pedagogica": (
            "Alinear las cifras en C-D-U destaca el rol del cero en las "
            "decenas al comparar números con los mismos dígitos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["6", "0", "8"],
                ["6", "8", "0"],
                ["6", "1", "8"],
            ],
        },
    },
    "P-MA03-05-B": {
        "pregunta_id": "P-MA03-05-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Canje en valor posicional: 4 C, 12 D y 5 U",
        "orientacion": (
            "Recuerda que 10 decenas forman 1 centena. Canjea 10 de las 12 "
            "decenas hacia la columna de Centenas."
        ),
        "fundamentacion_pedagogica": (
            "Organizar 4 C, 12 D y 5 U en tabla previene escribir 4125 en "
            "lugar de reagrupar 10 decenas como 1 centena."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [["4", "12", "5"]],
            "columna_destacada": 1,
            "leyenda": "Canje: 10 decenas = 1 centena",
        },
    },
    "P-MA03-06-B": {
        "pregunta_id": "P-MA03-06-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Sustracción con canje: 432 - 157",
        "orientacion": (
            "Resta desde las unidades (U) hacia las centenas (C) realizando "
            "los canjes necesarios cuando el dígito de arriba es menor."
        ),
        "fundamentacion_pedagogica": (
            "Alinear minuendo y sustraendo en C-D-U organiza el algoritmo "
            "de resta con doble canje sin calcular el resultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Centenas (C)", "Decenas (D)", "Unidades (U)"],
            "filas": [
                ["4", "3", "2"],
                ["1", "5", "7"],
            ],
        },
    },
    "P-MA03-07-B": {
        "pregunta_id": "P-MA03-07-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Relación inversa en ventas de cuadernos",
        "orientacion": (
            "Usa las dos partes (340 y 260) y el total (600) para hallar "
            "el resultado de 600 - 260 sin volver a calcular."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el trío parte-parte-todo refuerza la relación inversa "
            "entre adición y sustracción."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["Mañana: 340", "Tarde: 260", "Total: 600"],
            "mostrar_arcos": False,
        },
    },
    "P-MA03-08-B": {
        "pregunta_id": "P-MA03-08-B",
        "tipo_componente": "grupos_concretos",
        "titulo": "Huerta con 8 hileras de 4 plantas",
        "orientacion": (
            "Observa las 8 filas con 4 plantas en cada una para visualizar "
            "el producto 8 × 4."
        ),
        "fundamentacion_pedagogica": (
            "El arreglo rectangular de 8 × 4 concretiza la situación "
            "multiplicativa de la huerta sin mostrar el total."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "matriz",
            "filas": 8,
            "columnas": 4,
            "etiqueta_filas": "8 hileras",
            "etiqueta_columnas": "4 plantas por hilera",
            "color": "#15803d",
        },
    },
    "P-MA03-09-B": {
        "pregunta_id": "P-MA03-09-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Multiplicación inversa para 45 ÷ 5",
        "orientacion": (
            "Busca qué número multiplicado por 5 da como resultado 45."
        ),
        "fundamentacion_pedagogica": (
            "Expresar 45 ÷ 5 como la igualdad 5 × ? = 45 apoya la conexión "
            "inversa entre división y tabla del 5."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "5 × ?", "etiqueta": "5 × ?"},
            "derecho": {"tipo": "bloque_constante", "valor": "45", "etiqueta": "45"},
        },
    },
    "P-MA03-10-B": {
        "pregunta_id": "P-MA03-10-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "6 paquetes de galletas a $80 cada uno",
        "orientacion": (
            "Cada tarjeta representa un paquete de $80. Multiplica 6 × 80 "
            "o suma las 6 cantidades iguales."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los 6 paquetes de igual precio concreta la estructura "
            "multiplicativa del problema de dinero."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["$80", "$80", "$80", "$80", "$80", "$80"],
            "mostrar_arcos": False,
        },
    },
    "P-MA03-19-B": {
        "pregunta_id": "P-MA03-19-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Avance de días cruzando de abril a mayo",
        "orientacion": (
            "Parte el 28 de abril y cuenta 5 días hacia adelante recordando "
            "que abril termina el día 30."
        ),
        "fundamentacion_pedagogica": (
            "Secuenciar los días de transición de fin de mes apoya el conteo "
            "en el calendario sin mostrar la fecha de término."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["28 abr", "29 abr", "30 abr", "1 may", "2 may", "?"],
            "mostrar_arcos": True,
        },
    },
    "P-MA03-20-B": {
        "pregunta_id": "P-MA03-20-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Reloj análogo: un cuarto de hora antes de las 6:00",
        "orientacion": (
            "Observa la hora anterior a las 6 y cuántos minutos marca el "
            "minutero al apuntar al 9 (15 minutos antes de la hora en punto)."
        ),
        "fundamentacion_pedagogica": (
            "El reloj análogo ayuda a visualizar que 'un cuarto para las 6' "
            "aún corresponde a la hora 5 con 45 minutos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "reloj_analogo",
            "hora": 5,
            "minutos": 45,
        },
    },
    "P-MA03-22-B": {
        "pregunta_id": "P-MA03-22-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Masa total en kilogramos (500 g + 500 g + 1 kg)",
        "orientacion": (
            "Agrupa primero las dos bolsas de 500 g (recuerda que 1 000 g = 1 kg) "
            "y luego súmalas a la bolsa de 1 kg."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar los productos en tabla facilita convertir 500 g + 500 g "
            "a kilogramos antes de sumar con la sal."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Producto en balanza", "Masa"],
            "filas": [
                ["Bolsa de azúcar 1", "500 g"],
                ["Bolsa de azúcar 2", "500 g"],
                ["Bolsa de sal", "1 kg"],
            ],
            "leyenda": "Referencia: 1 000 gramos (g) = 1 kilogramo (kg)",
        },
    },
    "P-MA03-24-B": {
        "pregunta_id": "P-MA03-24-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Puntajes ubicados en la recta numérica",
        "orientacion": (
            "Observa los puntajes 3, 5, 8, 9 y 11 ordenados en la recta para "
            "identificar el menor (extremo izquierdo) y el mayor (extremo derecho)."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar los datos sobre la recta ordena visualmente el conjunto "
            "para identificar mínimo y máximo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 2,
            "max": 12,
            "paso_marcas": 1,
            "marcas_etiquetadas": [2, 3, 5, 8, 9, 11, 12],
            "marcas_ocultas": [],
        },
    },
    # =========================================================================
    # SUBLOTE 5.3 (19 implementados + 6 no requiere apoyo = 25 preguntas)
    # =========================================================================
    "P-MA03-25-B": {
        "pregunta_id": "P-MA03-25-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Desglose del pictograma de botellas (clave = 10)",
        "orientacion": (
            "Calcula por separado el valor de las 3 botellas completas y el "
            "valor de la media botella (la mitad de 10), luego súmalos."
        ),
        "fundamentacion_pedagogica": (
            "Separar los símbolos completos del medio símbolo ayuda a "
            "interpretar fracciones de ícono en pictogramas con escala."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Dibujos en 3.º A", "Valor por clave (1 = 10)", "Botellas"],
            "filas": [
                ["3 botellas completas", "3 × 10", "?"],
                ["Media botella", "Mitad de 10", "?"],
            ],
        },
    },
    "P-MA03-26-B": {
        "pregunta_id": "P-MA03-26-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Diagrama de puntos: 2 o más hermanos",
        "orientacion": (
            "Cuenta únicamente los puntos ubicados sobre el 2 y sobre el 3 "
            "(2 o más hermanos)."
        ),
        "fundamentacion_pedagogica": (
            "Graficar el diagrama de puntos completo permite delimitar "
            "visualmente las columnas que cumplen la condición '2 o más'."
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
    "P-MA05-04-B": {
        "pregunta_id": "P-MA05-04-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Interpretación del resto: furgones necesarios",
        "orientacion": (
            "Divide 130 entre 8 para saber cuántos furgones se llenan completos. "
            "Si sobran estudiantes (resto), recuerda agregar un furgón adicional."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar el cociente y el resto en tabla destaca que en "
            "problemas de transporte el resto exige redondear hacia arriba."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Dato del problema", "Valor"],
            "filas": [
                ["Total de estudiantes", "130"],
                ["Capacidad máxima por furgón", "8 estudiantes"],
                ["Si hay resto en 130 ÷ 8", "Se necesita 1 furgón extra"],
            ],
        },
    },
    "P-MA05-06-B": {
        "pregunta_id": "P-MA05-06-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Pasos: recaudación y reparto entre 3 socios",
        "orientacion": (
            "Calcula primero el total recaudado por las 15 poleras y luego "
            "reparte ese monto en 3 partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar los dos pasos del problema combinatorio en tabla "
            "organiza el procedimiento sin ejecutar los cálculos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Paso", "Operación", "Monto ($)"],
            "filas": [
                ["1. Recaudación total", "15 × $4 000", "?"],
                ["2. Parte de cada socio", "Total ÷ 3", "?"],
            ],
        },
    },
    "P-MA05-13-B": {
        "pregunta_id": "P-MA05-13-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Sustracción decimal alineada: 2,5 - 0,625",
        "orientacion": (
            "Completa ceros en 2,500 para alinear hasta la milésima con "
            "0,625 antes de restar."
        ),
        "fundamentacion_pedagogica": (
            "Alinear 2,500 y 0,625 por la coma decimal facilita el canje "
            "desde los décimos hacia centésimos y milésimos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["U", ",", "d", "c", "m"],
            "filas": [
                ["2", ",", "5", "0", "0"],
                ["0", ",", "6", "2", "5"],
            ],
        },
    },
    "P-MA05-27-B": {
        "pregunta_id": "P-MA05-27-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Diagrama de tallo y hojas para hallar el máximo",
        "orientacion": (
            "Observa el tallo más grande y su hoja mayor, aplicando la clave "
            "2 | 3 = 23 para leer el dato completo."
        ),
        "fundamentacion_pedagogica": (
            "Presentar el diagrama en tabla Tallo | Hojas facilita leer el "
            "valor máximo combinando tallo y hoja."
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
    "P-MA06-05-B": {
        "pregunta_id": "P-MA06-05-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Ubicación de 11/4 entre enteros consecutivos",
        "orientacion": (
            "Observa cuántos enteros completos de 4 cuartos se llenan con "
            "11/4 y en qué entero siguiente queda el resto."
        ),
        "fundamentacion_pedagogica": (
            "Representar 11 cuartos en barras consecutivas de 4 partes hace "
            "visible entre qué dos naturales se ubica la fracción impropia."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "De 0 a 1", "partes_totales": 4, "partes_pintadas": 4, "color": "#2563eb"},
                {"etiqueta": "De 1 a 2", "partes_totales": 4, "partes_pintadas": 4, "color": "#2563eb"},
                {"etiqueta": "De 2 a 3", "partes_totales": 4, "partes_pintadas": 3, "color": "#059669"},
            ],
        },
    },
    "P-MA06-06-B": {
        "pregunta_id": "P-MA06-06-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Denominador común para restar 7/4 - 2/3",
        "orientacion": (
            "Amplifica 7/4 y 2/3 para expresarlos con el mismo denominador "
            "(12) y luego resta los numeradores."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar la búsqueda de fracciones equivalentes con "
            "denominador 12 ordena la sustracción de fracciones heterogéneas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Fracción original", "Equivalente con denominador 12"],
            "filas": [
                ["7/4", "? / 12"],
                ["2/3", "? / 12"],
            ],
        },
    },
    "P-MA06-07-B": {
        "pregunta_id": "P-MA06-07-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Reparto de 7,5 litros en 3 jarras iguales",
        "orientacion": (
            "La barra completa representa 7,5 litros divididos en 3 jarras "
            "iguales. Calcula cuántos litros corresponden a 1 jarra."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de barra en tercios concretiza la división de un "
            "decimal por un número natural."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 3,
            "partes_pintadas": 1,
            "color": "#0284c7",
            "leyenda": "Total bidón = 7,5 L repartidos en 3 jarras iguales",
        },
    },
    "P-MA06-08-B": {
        "pregunta_id": "P-MA06-08-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tramos recorridos del ciclista (meta: 10 km)",
        "orientacion": (
            "Suma primero los dos tramos recorridos alineando las comas "
            "(3,450 + 4,125) y luego réstalo a la meta de 10,000 km."
        ),
        "fundamentacion_pedagogica": (
            "Alinear los tres decimales hasta la milésima en tabla organiza "
            "el problema de dos pasos sin ejecutar los cálculos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Tramo", "Entero", ",", "d", "c", "m"],
            "filas": [
                ["Tramo 1", "3", ",", "4", "5", "0"],
                ["Tramo 2", "4", ",", "1", "2", "5"],
                ["Meta total", "10", ",", "0", "0", "0"],
            ],
        },
    },
    "P-MA06-12-B": {
        "pregunta_id": "P-MA06-12-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Desigualdad triangular: varillas de 2, 3 y 7 cm",
        "orientacion": (
            "Compara el largo total de las dos varillas más cortas juntas "
            "(2 cm + 3 cm) frente a la varilla más larga (7 cm)."
        ),
        "fundamentacion_pedagogica": (
            "Alinear visualmente la suma de los dos lados menores frente al "
            "lado de 7 cm hace evidente si alcanzan a cerrar un triángulo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "2 cm + 3 cm", "partes_totales": 7, "partes_pintadas": 5, "color": "#2563eb"},
                {"etiqueta": "Varilla de 7 cm", "partes_totales": 7, "partes_pintadas": 7, "color": "#dc2626"},
            ],
        },
    },
    "P-MA06-17-B": {
        "pregunta_id": "P-MA06-17-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Ángulos interiores de un cuadrilátero",
        "orientacion": (
            "Suma los tres ángulos conocidos (90°, 85° y 110°) y recuerda "
            "cuánto suman en total los cuatro ángulos de cualquier cuadrilátero."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los ángulos conocidos junto a la incógnita facilita "
            "aplicar la suma de ángulos interiores del cuadrilátero (360°)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Ángulo interior", "Medida"],
            "filas": [
                ["Ángulo 1", "90°"],
                ["Ángulo 2", "85°"],
                ["Ángulo 3", "110°"],
                ["Ángulo 4", "?"],
            ],
            "leyenda": "Suma total de ángulos interiores de un cuadrilátero = 360°",
        },
    },
    "P-MA06-18-B": {
        "pregunta_id": "P-MA06-18-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Caja rectangular de 5 × 3 × 2 cm",
        "orientacion": (
            "Calcula el área de cada uno de los tres pares de caras opuestas "
            "(5×3, 5×2 y 3×2) y súmalas para obtener el área total."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar las tres dimensiones sobre el paralelepípedo facilita "
            "identificar los tres pares de caras rectangulares."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "paralelepipedo",
            "largo": "5 cm",
            "ancho": "3 cm",
            "alto": "2 cm",
        },
    },
    "P-MA06-19-B": {
        "pregunta_id": "P-MA06-19-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cubo de madera con aristas de 4 cm",
        "orientacion": (
            "En un cubo el largo, el ancho y el alto miden lo mismo (4 cm). "
            "Multiplica las tres dimensiones para hallar su volumen."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el cubo rotulado ayuda a distinguir volumen (4×4×4) "
            "de área superficial (6×4×4)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "4 cm",
        },
    },
    "P-MA06-20-B": {
        "pregunta_id": "P-MA06-20-B",
        "tipo_componente": "recta_numerica",
        "titulo": "Escala del transportador desde 20° (+115°)",
        "orientacion": (
            "Parte en la marca de 20° y avanza 115° en la misma escala para "
            "hallar la marca del segundo rayo."
        ),
        "fundamentacion_pedagogica": (
            "Representar la escala graduada desde 20° con sentido de avance "
            "apoya la construcción de ángulos con origen desplazado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 0,
            "max": 160,
            "paso_marcas": 20,
            "marcas_etiquetadas": [0, 20, 40, 60, 80, 100, 120, 140, 160],
            "marcas_ocultas": [],
            "punto_inicio": 20,
            "direccion_flecha": {
                "desde": 20,
                "sentido": "derecha",
                "etiqueta": "Avanza 115° en la misma escala →",
            },
        },
    },
    "P-MA06-21-B": {
        "pregunta_id": "P-MA06-21-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo isósceles con ángulo superior de 40°",
        "orientacion": (
            "Los tres ángulos interiores suman 180°. Resta 40° a 180° y "
            "reparte el resultado en dos ángulos basales iguales."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar 40° en el vértice superior y ? en ambos ángulos basales "
            "muestra la simetría del triángulo isósceles."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_angulos",
            "angulos": ["?", "?", "40°"],
        },
    },
    "P-MA06-22-B": {
        "pregunta_id": "P-MA06-22-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Diagramas de tallo y hojas: Grupo 1 y Grupo 2",
        "orientacion": (
            "Identifica el puntaje mayor del Grupo 2 y el puntaje menor del "
            "Grupo 1 usando la clave 3 | 5 = 35, luego calcula su diferencia."
        ),
        "fundamentacion_pedagogica": (
            "Presentar ambos grupos en formato tabular Tallo | Hojas facilita "
            "leer los extremos de cada distribución sin confundir tallos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Grupo", "Tallo", "Hojas"],
            "filas": [
                ["Grupo 1", "2", "1, 2, 4"],
                ["Grupo 1", "3", "0, 2"],
                ["Grupo 2", "3", "1, 4, 6"],
                ["Grupo 2", "4", "0, 2"],
            ],
            "leyenda": "Clave: 3 | 5 = 35 puntos",
        },
    },
    "P-MA06-24-B": {
        "pregunta_id": "P-MA06-24-B",
        "tipo_componente": "grafico_datos",
        "titulo": "Libros leídos por 6.º A y 6.º B (Marzo y Abril)",
        "orientacion": (
            "Fíjate únicamente en las barras verdes correspondientes a 6.º B "
            "en Marzo y en Abril para sumar su total."
        ),
        "fundamentacion_pedagogica": (
            "Diferenciar por color las series de 6.º A y 6.º B en el gráfico "
            "ayuda a filtrar los datos pertinentes del curso consultado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 25,
            "paso_eje": 5,
            "etiqueta_y": "Libros",
            "barras": [
                {"etiqueta": "Mar 6ºA", "valor": 18, "color": "#94a3b8"},
                {"etiqueta": "Mar 6ºB", "valor": 15, "color": "#059669"},
                {"etiqueta": "Abr 6ºA", "valor": 14, "color": "#94a3b8"},
                {"etiqueta": "Abr 6ºB", "valor": 22, "color": "#059669"},
            ],
        },
    },
    "P-MA07-02-B": {
        "pregunta_id": "P-MA07-02-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "División de fracciones: cuántas veces cabe 1/4 en 3/4",
        "orientacion": (
            "Compara la barra de 3/4 arriba con la unidad de medida 1/4 abajo "
            "para contar cuántas veces cabe."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de barras alineadas concretiza el sentido de medida "
            "(cuántas veces cabe) de la división de fracciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "3/4", "partes_totales": 4, "partes_pintadas": 3, "color": "#2563eb"},
                {"etiqueta": "1/4", "partes_totales": 4, "partes_pintadas": 1, "color": "#059669"},
            ],
        },
    },
    # =========================================================================
    # SUBLOTE 5.4 (24 implementados + 1 no requiere apoyo = 25 preguntas)
    # =========================================================================
    "P-MA07-03-B": {
        "pregunta_id": "P-MA07-03-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Reparto de 1,5 litros en vasos de 0,25 litros",
        "orientacion": (
            "Cada cuarto de litro equivale a 0,25 L (4 vasos por litro). "
            "Cuenta cuántos cuartos de litro hay en 1,5 litros."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 1,5 L en barras divididas en cuartos de 0,25 L "
            "conecta la división decimal con el conteo de cuartos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {"etiqueta": "1 litro (en 0,25 L)", "partes_totales": 4, "partes_pintadas": 4, "color": "#0284c7"},
                {"etiqueta": "0,5 litro (en 0,25 L)", "partes_totales": 4, "partes_pintadas": 2, "color": "#0284c7"},
            ],
        },
    },
    "P-MA07-04-B": {
        "pregunta_id": "P-MA07-04-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Descuento del 25 % sobre $200",
        "orientacion": (
            "El 100 % ($200) se divide en 4 partes iguales de 25 %. Calcula "
            "el valor de 1 parte para hallar el descuento."
        ),
        "fundamentacion_pedagogica": (
            "Relacionar 25 % con un cuarto de $200 facilita el cálculo "
            "proporcional del descuento."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 4,
            "partes_pintadas": 1,
            "color": "#059669",
            "leyenda": "Precio total = $200 (100 %) · 1 parte = 25 % de descuento",
        },
    },
    "P-MA07-05-B": {
        "pregunta_id": "P-MA07-05-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Posiciones de 45 000 para notación científica",
        "orientacion": (
            "Cuenta cuántos lugares se desplaza la coma desde el final del "
            "número hasta quedar entre el 4 y el 5 (un número entre 1 y 10)."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar las cifras en tabla posicional ayuda a determinar con "
            "precisión el exponente de la potencia de 10."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["DM", "UM", "C", "D", "U"],
            "filas": [["4", "5", "0", "0", "0"]],
            "columna_destacada": 0,
            "leyenda": "Forma científica: a × 10^n con 1 ≤ a < 10",
        },
    },
    "P-MA07-06-B": {
        "pregunta_id": "P-MA07-06-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Evaluación de 2x - 5 para x = -3",
        "orientacion": (
            "Sustituye x = -3 en 2x - 5 respetando el signo del producto "
            "2 × (-3) antes de restar 5."
        ),
        "fundamentacion_pedagogica": (
            "La tabla Entrada → Salida con valores de referencia negativos "
            "organiza la evaluación de expresiones algebraicas con enteros."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "x",
            "encabezado_salida": "2x - 5",
            "filas": [
                ["0", "-5"],
                ["-1", "-7"],
                ["-3", "?"],
            ],
        },
    },
    "P-MA07-07-B": {
        "pregunta_id": "P-MA07-07-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Agrupación de términos semejantes (a y b)",
        "orientacion": (
            "Opera por separado los coeficientes de la columna con a y los "
            "de la columna con b, cuidando los signos negativos."
        ),
        "fundamentacion_pedagogica": (
            "Separar las variables en columnas ordena la reducción de "
            "términos semejantes con coeficientes enteros."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Términos con a", "Términos con b"],
            "filas": [
                ["4a", "+2b"],
                ["-7a", "-5b"],
            ],
        },
    },
    "P-MA07-09-B": {
        "pregunta_id": "P-MA07-09-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada para x/4 = 6",
        "orientacion": (
            "Si la cuarta parte de x equivale a 6, usa la operación inversa "
            "de dividir por 4 para hallar el valor de x."
        ),
        "fundamentacion_pedagogica": (
            "Representar x/4 = 6 en equilibrio refuerza la operación inversa "
            "multiplicativa para despejar la incógnita."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "x ÷ 4", "etiqueta": "Cuarta parte de x"},
            "derecho": {"tipo": "bloque_constante", "valor": "6", "etiqueta": "6"},
        },
    },
    "P-MA07-10-B": {
        "pregunta_id": "P-MA07-10-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Hexágono regular y sus 6 ángulos exteriores",
        "orientacion": (
            "En un hexágono regular los 6 ángulos exteriores miden lo mismo "
            "y juntos suman 360°."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el hexágono regular conecta sus 6 vértices congruentes "
            "con la división de 360° en 6 partes iguales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "poligono_regular",
            "lados": 6,
            "leyenda": "6 ángulos exteriores iguales · Suma total = 360°",
        },
    },
    "P-MA07-12-B": {
        "pregunta_id": "P-MA07-12-B",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Bisectriz: división de 76° en dos partes iguales",
        "orientacion": (
            "La bisectriz divide el ángulo de 76° exactamente en dos ángulos "
            "iguales. Calcula cuánto mide una mitad."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de barra en dos mitades iguales concretiza la acción "
            "de bisecar un ángulo de 76°."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 2,
            "partes_pintadas": 1,
            "color": "#2563eb",
            "leyenda": "Ángulo total = 76° dividido en 2 ángulos iguales",
        },
    },
    "P-MA07-13-B": {
        "pregunta_id": "P-MA07-13-B",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo de base 10 m y área 30 m²",
        "orientacion": (
            "Recuerda que Área = (base × altura) ÷ 2. Con base = 10 m y "
            "Área = 30 m², despeja la altura h."
        ),
        "fundamentacion_pedagogica": (
            "Rotular base = 10 m y h = ? sobre el triángulo organiza el "
            "problema inverso de cálculo de altura desde el área."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_base_altura",
            "base": "10 m",
            "altura": "?",
        },
    },
    "P-MA07-15-B": {
        "pregunta_id": "P-MA07-15-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Proyección muestral al total de 1 000 ampolletas",
        "orientacion": (
            "Aplica el 4 % observado en la muestra (1 de cada 25) al total "
            "de 1 000 ampolletas de la fábrica."
        ),
        "fundamentacion_pedagogica": (
            "Organizar la proporción muestra → población en tabla facilita "
            "estimar la cantidad esperada sobre 1 000 unidades."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Conjunto", "Total ampolletas", "Defectuosas (4 %)"],
            "filas": [
                ["Muestra", "25", "1"],
                ["Fábrica completa", "1 000", "?"],
            ],
        },
    },
    "P-MA07-16-B": {
        "pregunta_id": "P-MA07-16-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Datos para ordenar y hallar la mediana",
        "orientacion": (
            "Ordena primero los 5 datos de menor a mayor y luego identifica "
            "el valor que queda exactamente en el centro."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los datos desordenados en tarjetas evita el error de "
            "tomar el valor central sin haber ordenado antes el conjunto."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["9", "3", "11", "5", "7"],
            "mostrar_arcos": False,
        },
    },
    "P-MA07-17-B": {
        "pregunta_id": "P-MA07-17-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Distribución de edades con valor extremo",
        "orientacion": (
            "Observa los cuatro datos cercanos entre 12 y 14 frente al dato "
            "extremo (48) para decidir si la media (20) o la mediana (13) representa mejor al grupo."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar los 5 valores ordenados hace evidente cómo el dato "
            "atípico 48 desplaza la media lejos de la mayoría del grupo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["12", "13", "13", "14", "48 (extremo)"],
            "mostrar_arcos": False,
        },
    },
    "P-MA07-18-B": {
        "pregunta_id": "P-MA07-18-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Frecuencia relativa decimal del color azul",
        "orientacion": (
            "Expresa la razón 10 de 25 como fracción (10/25) y divídela o "
            "amplifícala a denominador 100 para escribirla como decimal."
        ),
        "fundamentacion_pedagogica": (
            "Organizar frecuencia absoluta, total y razón en tabla apoya el "
            "paso de fracción a decimal."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Evento", "Frecuencia", "Razón", "Decimal"],
            "filas": [
                ["Color azul", "10", "10 / 25", "?"],
                ["Total giros", "25", "25 / 25", "1"],
            ],
        },
    },
    "P-MA07-19-B": {
        "pregunta_id": "P-MA07-19-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Espacio muestral de dos monedas",
        "orientacion": (
            "Cada casilla representa un resultado posible al lanzar ambas "
            "monedas. Cuenta cuántos tienen exactamente una Cara y un Sello."
        ),
        "fundamentacion_pedagogica": (
            "La tabla 2 × 2 organiza los 4 resultados equiprobables evitando "
            "el error de pensar que solo hay 3 casos (CC, CS, SS)."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "doble_entrada",
            "titulo_filas": "Moneda 1",
            "titulo_columnas": "Moneda 2",
            "filas": ["Cara", "Sello"],
            "columnas": ["Cara", "Sello"],
            "texto_celda": "•",
        },
    },
    "P-MA08-02-B": {
        "pregunta_id": "P-MA08-02-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Tasa de variación de temperatura por hora",
        "orientacion": (
            "Divide la variación total (-4,5 °C) entre el tiempo transcurrido "
            "(1,5 horas), conservando el signo negativo del descenso."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar variación total y tiempo en tabla organiza el "
            "cociente de números racionales con signo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Magnitud", "Dato"],
            "filas": [
                ["Variación total", "-4,5 °C"],
                ["Tiempo total", "1,5 horas"],
                ["Variación por hora", "-4,5 ÷ 1,5 = ?"],
            ],
        },
    },
    "P-MA08-03-B": {
        "pregunta_id": "P-MA08-03-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Potencia de una potencia: (3²)³",
        "orientacion": (
            "Elevar 3² al cubo significa multiplicar 3² por sí mismo 3 veces. "
            "Suma los exponentes para expresarlo como una sola potencia de base 3."
        ),
        "fundamentacion_pedagogica": (
            "Desplegar (3²)³ como tres factores iguales de 3² evita el error "
            "frecuente de sumar 2 + 3 en vez de multiplicar 2 × 3."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["3²", "×", "3²", "×", "3²"],
            "mostrar_arcos": False,
        },
    },
    "P-MA08-04-B": {
        "pregunta_id": "P-MA08-04-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Referencia de cuadrados perfectos",
        "orientacion": (
            "Ubica entre qué dos cuadrados perfectos consecutivos se encuentra "
            "el número 50 para acotar √50."
        ),
        "fundamentacion_pedagogica": (
            "Proveer una tabla de cuadrados perfectos cercanos apoya la "
            "estimación de raíces cuadradas inexactas en 8.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Número (n)", "5", "6", "7", "8", "9"],
            "filas": [["Cuadrado (n²)", "25", "36", "49", "64", "81"]],
            "leyenda": "Compara 50 con los cuadrados de la fila inferior.",
        },
    },
    "P-MA08-05-B": {
        "pregunta_id": "P-MA08-05-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Interés simple anual del 10 % sobre $50 000",
        "orientacion": (
            "Calcula primero el 10 % de $50 000 (interés del año) y luego "
            "súmalo al capital inicial."
        ),
        "fundamentacion_pedagogica": (
            "Desglosar capital inicial, interés anual y monto final en tabla "
            "previene entregar solo el interés en vez del total acumulado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Concepto", "Porcentaje", "Monto ($)"],
            "filas": [
                ["Capital inicial", "100 %", "$50 000"],
                ["Interés anual", "+10 %", "?"],
                ["Total al año", "110 %", "?"],
            ],
        },
    },
    "P-MA08-06-B": {
        "pregunta_id": "P-MA08-06-B",
        "tipo_componente": "tabla_datos",
        "titulo": "Factor común en la expresión 4x + 12",
        "orientacion": (
            "Observa el factor común (4) presente en ambos términos y escribe "
            "el producto usando paréntesis."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer cada término como producto del máximo factor común "
            "apoya la factorización sin escribir la expresión final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Término original", "Descomposición con factor 4"],
            "filas": [
                ["4x", "4 · x"],
                ["12", "4 · 3"],
            ],
        },
    },
    "P-MA08-07-B": {
        "pregunta_id": "P-MA08-07-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Máquina funcional lineal (buscar entrada x)",
        "orientacion": (
            "Identifica la regla que transforma x en y en las tres primeras "
            "filas y úsala al revés para hallar x cuando y = 35."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar la tabla con la incógnita en la columna Entrada destaca "
            "que se busca la preimagen de y = 35."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Entrada (x)",
            "encabezado_salida": "Salida (y)",
            "filas": [
                ["1", "5"],
                ["2", "10"],
                ["3", "15"],
                ["?", "35"],
            ],
        },
    },
    "P-MA08-08-B": {
        "pregunta_id": "P-MA08-08-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza equilibrada: 5x - 6 = 2x + 12",
        "orientacion": (
            "Agrupa los términos con x en un platillo y los términos numéricos "
            "en el otro manteniendo siempre el equilibrio."
        ),
        "fundamentacion_pedagogica": (
            "Presentar ambos miembros en equilibrio apoya la resolución de "
            "ecuaciones con incógnita a ambos lados."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "5x - 6", "etiqueta": "5x - 6"},
            "derecho": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "2x + 12", "etiqueta": "2x + 12"},
        },
    },
    "P-MA08-09-B": {
        "pregunta_id": "P-MA08-09-B",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Inecuación con coeficiente negativo: -2x > 10",
        "orientacion": (
            "Al dividir ambos lados por un número negativo (-2), recuerda "
            "qué sucede con el sentido del signo de desigualdad (>)."
        ),
        "fundamentacion_pedagogica": (
            "Recordar la atención al signo de desigualdad al dividir por "
            "negativo apoya la resolución sin revelar la solución final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "comparacion_neutra",
            "izquierdo": {"tipo": "bloques_algebraicos", "grupos": 1, "expresion": "-2x", "etiqueta": "Mayor que 10 (>)"},
            "derecho": {"tipo": "bloque_constante", "valor": "10", "etiqueta": "10"},
        },
    },
    "P-MA08-10-B": {
        "pregunta_id": "P-MA08-10-B",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de función afín para hallar f(x)",
        "orientacion": (
            "Identifica el valor inicial cuando x = 0 (coeficiente de posición) "
            "y cuánto aumenta y cada vez que x sube en 1 (pendiente)."
        ),
        "fundamentacion_pedagogica": (
            "Presentar la tabla ordenada desde x = 0 destaca visualmente los "
            "dos parámetros (pendiente e intercepto) de la función afín."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "x",
            "encabezado_salida": "f(x)",
            "filas": [
                ["0", "2"],
                ["1", "6"],
                ["2", "10"],
                ["3", "14"],
            ],
        },
    },
    "P-MA08-14-B": {
        "pregunta_id": "P-MA08-14-B",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Doble reflexión del punto Q(3, 5)",
        "orientacion": (
            "Parte en Q(3, 5): primero refleja respecto del eje X y luego "
            "refleja el punto intermedio respecto del eje Y."
        ),
        "fundamentacion_pedagogica": (
            "Graficar Q(3, 5) en los cuatro cuadrantes apoya seguir paso a "
            "paso la composición de reflexiones axiales sin dibujar Q''."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -6,
            "max": 6,
            "punto": {"x": 3, "y": 5, "etiqueta": "Q(3, 5)"},
            "leyenda": "Paso 1: reflejar en eje X · Paso 2: reflejar en eje Y",
        },
    },
}

SIN_APOYO_FASE_15: dict[str, dict] = {
    # Sublote 5.1 (7 no requiere apoyo)
    "P-MA01-07-B": {
        "pregunta_id": "P-MA01-07-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la estrategia de cálculo mental usando dobles (6 + 7); "
            "descomponerla gráficamente sustituiría la estrategia mental evaluada."
        ),
    },
    "P-MA01-13-B": {
        "pregunta_id": "P-MA01-13-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión literal de relaciones espaciales arriba/medio/abajo "
            "dadas explícitamente en el texto; dibujar el estante rotulado revelaría la respuesta."
        ),
    },
    "P-MA01-14-B": {
        "pregunta_id": "P-MA01-14-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa reconocimiento del nombre de la esfera a partir de un objeto "
            "cotidiano conocido (pelota de fútbol); no requiere esquema adicional."
        ),
    },
    "P-MA01-15-B": {
        "pregunta_id": "P-MA01-15-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa reconocimiento conceptual de línea recta vs curva al seguir "
            "el borde de una regla; no requiere representación gráfica adicional."
        ),
    },
    "P-MA01-17-B": {
        "pregunta_id": "P-MA01-17-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa secuencia temporal cotidiana de días de la semana (mañana "
            "de domingo); mostrar una tira ordenada revelaría inmediatamente la respuesta."
        ),
    },
    "P-MA02-06-B": {
        "pregunta_id": "P-MA02-06-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo mental con dobles y reversibilidad (doble de 8 es 16 → 16 - 8), "
            "relación ya explicitada en el enunciado."
        ),
    },
    "P-MA02-08-B": {
        "pregunta_id": "P-MA02-08-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la propiedad del cero como elemento neutro en la adición "
            "(0 + 29); no requiere soporte visual adicional."
        ),
    },
    # Sublote 5.2 (4 no requiere apoyo)
    "P-MA02-14-B": {
        "pregunta_id": "P-MA02-14-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión literal de orden izquierda-derecha en una fila "
            "de cuatro objetos; dibujar la fila rotulada mostraría directamente la respuesta."
        ),
    },
    "P-MA03-04-B": {
        "pregunta_id": "P-MA03-04-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la estrategia de cálculo mental 'sumar en vez de restar' "
            "para 70 - 27; escribir la descomposición alteraría la estrategia evaluada."
        ),
    },
    "P-MA03-15-B": {
        "pregunta_id": "P-MA03-15-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa imaginación espacial para identificar el cuerpo 3D que se "
            "forma al doblar una red de 1 cuadrado y 4 triángulos; mostrar la pirámide armada revelaría la respuesta."
        ),
    },
    "P-MA03-17-B": {
        "pregunta_id": "P-MA03-17-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa clasificación conceptual de una acción cotidiana concreta "
            "(empujar un libro en línea recta) como traslación, reflexión o rotación."
        ),
    },
    # Sublote 5.3 (6 no requiere apoyo)
    "P-MA05-02-B": {
        "pregunta_id": "P-MA05-02-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo mental aplicando 'doblar y dividir por 2' repetidamente "
            "en 25 × 12; escribir las transformaciones sustituiría el cálculo mental."
        ),
    },
    "P-MA05-05-B": {
        "pregunta_id": "P-MA05-05-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa prioridad de operaciones con paréntesis en (20 - 8) ÷ 4 + 5; "
            "desglosar el orden de pasos alteraría la validez del diagnóstico."
        ),
    },
    "P-MA06-02-B": {
        "pregunta_id": "P-MA06-02-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa evaluación simbólica directa de la expresión combinada "
            "(450 + 150) ÷ 3 - 80 respetando la jerarquía de operaciones."
        ),
    },
    "P-MA06-15-B": {
        "pregunta_id": "P-MA06-15-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa conocimiento conceptual directo de la medida en grados de "
            "un ángulo extendido (media vuelta completa)."
        ),
    },
    "P-MA06-16-B": {
        "pregunta_id": "P-MA06-16-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la propiedad conceptual de congruencia entre ángulos "
            "opuestos por el vértice; rotular ambos ángulos revelaría la medida."
        ),
    },
    "P-MA06-23-B": {
        "pregunta_id": "P-MA06-23-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual de independencia de lanzamientos de "
            "una moneda equilibrada (ausencia de 'memoria' del azar)."
        ),
    },
    # Sublote 5.4 (1 no requiere apoyo)
    "P-MA08-01-B": {
        "pregunta_id": "P-MA08-01-B",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa cálculo simbólico directo de división de números enteros "
            "((-72) ÷ 9) aplicando la regla de los signos."
        ),
    },
}
