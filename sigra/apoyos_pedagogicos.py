"""Módulo independiente de apoyos pedagógicos inclusivos deterministas para SIGRA.

Define apoyos matemáticos reutilizables vinculados por `pregunta_id` al banco
existente de SIGRA, junto con el catálogo de revisión docente (estados reales,
fundamentación pedagógica y preguntas que no requieren apoyo), sin modificar el
motor adaptativo ni el banco de preguntas original.
"""

from __future__ import annotations

from copy import deepcopy
import re

from sigra.apoyo_auditivo import obtener_apoyo_auditivo_pregunta
from sigra.apoyo_segmentacion import obtener_segmentacion_pregunta
from sigra.modalidades_respuesta import obtener_modalidades_pregunta
from sigra.apoyos_fase13 import APOYOS_FASE_13, SIN_APOYO_FASE_13
from sigra.apoyos_fase14 import APOYOS_FASE_14, SIN_APOYO_FASE_14
from sigra.apoyos_fase15 import APOYOS_FASE_15, SIN_APOYO_FASE_15
from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS, normalizar_respuesta
from sigra.mapa_curricular import FAMILIAS_SIGRA, MAPA_CURRICULAR

TIPOS_COMPONENTE_VALIDOS: frozenset[str] = frozenset(
    {
        "recta_numerica",
        "bloques_valor_posicional",
        "grupos_concretos",
        "modelo_fraccion",
        "balanza_igualdad",
        "patron_secuencia",
        "cuadricula_plano",
        "figura_geometrica",
        "tabla_datos",
        "grafico_datos",
    }
)

ETIQUETAS_TIPO_COMPONENTE: dict[str, str] = {
    "recta_numerica": "Recta numérica",
    "bloques_valor_posicional": "Bloques de valor posicional",
    "grupos_concretos": "Material concreto / grupos",
    "modelo_fraccion": "Modelo de fracciones",
    "balanza_igualdad": "Balanza de igualdad",
    "patron_secuencia": "Patrón / secuencia",
    "cuadricula_plano": "Cuadrícula / plano cartesiano",
    "figura_geometrica": "Figura geométrica",
    "tabla_datos": "Tabla estructurada",
    "grafico_datos": "Gráfico / pictograma",
}

ESTADOS_REVISION_VALIDOS: tuple[str, ...] = (
    "pendiente",
    "implementado",
    "revisado",
    "requiere_correccion",
    "no_requiere_apoyo",
)

ETIQUETAS_ESTADO_REVISION: dict[str, str] = {
    "pendiente": "Pendiente",
    "implementado": "Implementado",
    "revisado": "Revisado",
    "requiere_correccion": "Requiere corrección",
    "no_requiere_apoyo": "No requiere apoyo",
}

# Los 24 apoyos del Piloto (Fase 1.1) se conservan intactos; se añaden los 41
# apoyos implementados del Lote 2 (Fase 1.2) = 65 apoyos implementados.
CATALOGO_APOYOS: dict[str, dict] = {
    # =========================================================================
    # PILOTO (24 PREGUNTAS — INTACTOS)
    # =========================================================================
    # --- Sentido Numérico y Operaciones (Piloto: 4) ---
    "P-MA01-01-A": {
        "pregunta_id": "P-MA01-01-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Recta numérica con saltos iguales",
        "orientacion": (
            "Observa el tamaño de cada salto desde 5 hasta 15 y sigue "
            "el mismo salto hacia el signo de interrogación."
        ),
        "fundamentacion_pedagogica": (
            "La recta numérica con arcos uniformes permite visualizar el conteo "
            "de 5 en 5 como saltos de igual longitud sin exponer el término buscado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 0,
            "max": 25,
            "paso_marcas": 5,
            "marcas_etiquetadas": [0, 5, 10, 15, 25],
            "marcas_ocultas": [20],
            "saltos": [
                {"desde": 5, "hasta": 10, "etiqueta": "+5"},
                {"desde": 10, "hasta": 15, "etiqueta": "+5"},
            ],
            "salto_incognita": {
                "desde": 15,
                "hasta": 20,
                "etiqueta": "+5",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA02-09-A": {
        "pregunta_id": "P-MA02-09-A",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Bloques de decenas y unidades",
        "orientacion": (
            "Cada barra representa 1 decena (10) y cada cubito representa 1 unidad. "
            "Agrupa las decenas y las unidades de ambas cantidades."
        ),
        "fundamentacion_pedagogica": (
            "El material multibase descompone 34 y 25 en decenas y unidades para "
            "apoyar la adición comprensiva sin realizar la suma por el estudiante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "+",
            "grupos": [
                {
                    "etiqueta": "Biblioteca (34)",
                    "decenas": 3,
                    "unidades": 4,
                    "color": "#2563eb",
                },
                {
                    "etiqueta": "Libros nuevos (25)",
                    "decenas": 2,
                    "unidades": 5,
                    "color": "#059669",
                },
            ],
        },
    },
    "P-MA03-08-A": {
        "pregunta_id": "P-MA03-08-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Arreglo rectangular de grupos iguales",
        "orientacion": (
            "Observa los 7 grupos (filas) con 6 fichas en cada uno para visualizar "
            "la multiplicación."
        ),
        "fundamentacion_pedagogica": (
            "El arreglo bidimensional de 7 filas por 6 columnas representa la "
            "estructura multiplicativa como grupos iguales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "matriz",
            "filas": 7,
            "columnas": 6,
            "etiqueta_filas": "7 filas",
            "etiqueta_columnas": "6 fichas por fila",
            "color": "#2563eb",
        },
    },
    "P-MA07-01-A": {
        "pregunta_id": "P-MA07-01-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Recta numérica de números enteros",
        "orientacion": (
            "Ubica el punto de partida en -15, considera el 0 como referencia "
            "y avanza 28 unidades hacia la derecha."
        ),
        "fundamentacion_pedagogica": (
            "Representar el punto de inicio negativo, el 0 de referencia y el sentido "
            "del desplazamiento apoya la adición de enteros con distinto signo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": -20,
            "max": 20,
            "paso_marcas": 5,
            "marcas_etiquetadas": [-20, -15, -10, -5, 0, 5, 10, 15, 20],
            "marcas_ocultas": [],
            "punto_inicio": -15,
            "referencia_cero": True,
            "direccion_flecha": {
                "desde": -15,
                "sentido": "derecha",
                "etiqueta": "Avanza 28 unidades hacia la derecha →",
            },
        },
    },
    # --- Racionales, Proporcionalidad y Potencias (Piloto: 4) ---
    "P-MA04-08-A": {
        "pregunta_id": "P-MA04-08-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barra fraccionaria en partes iguales",
        "orientacion": (
            "Compara la cantidad de partes pintadas (numerador) con el total de "
            "partes iguales en que se dividió la barra (denominador)."
        ),
        "fundamentacion_pedagogica": (
            "La representación parte-todo en barra conecta el conteo visual de "
            "partes sombreadas y totales con la notación fraccionaria."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 8,
            "partes_pintadas": 5,
            "color": "#2563eb",
            "leyenda": "Barra dividida en 8 partes iguales",
        },
    },
    "P-MA05-09-A": {
        "pregunta_id": "P-MA05-09-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barras fraccionarias equivalentes",
        "orientacion": (
            "Compara el largo de 1/2 y 1/4 usando la barra de referencia en cuartos "
            "para juntar partes del mismo tamaño."
        ),
        "fundamentacion_pedagogica": (
            "Las barras alineadas facilitan identificar equivalencia entre medios y "
            "cuartos antes de sumar fracciones con distinto denominador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {
                    "etiqueta": "1/2",
                    "partes_totales": 2,
                    "partes_pintadas": 1,
                    "color": "#2563eb",
                },
                {
                    "etiqueta": "1/4",
                    "partes_totales": 4,
                    "partes_pintadas": 1,
                    "color": "#059669",
                },
                {
                    "etiqueta": "Referencia en cuartos",
                    "partes_totales": 4,
                    "partes_pintadas": 0,
                    "color": "#94a3b8",
                },
            ],
        },
    },
    "P-MA06-04-A": {
        "pregunta_id": "P-MA06-04-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Cuadrícula porcentual de 100 partes",
        "orientacion": (
            "La cuadrícula completa tiene 100 cuadritos (100 %) y está dividida en "
            "4 partes iguales. Observa cuántos cuadritos de 100 cubre 1 de esas 4 partes."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula 10×10 relaciona directamente el concepto de porcentaje "
            "(partes de 100) con la partición fraccionaria en cuartos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_cien",
            "filas": 10,
            "columnas": 10,
            "divisiones_iguales": 4,
            "partes_pintadas": 1,
            "color": "#2563eb",
            "leyenda": "Entero = 100 cuadritos (100 %), dividido en 4 partes iguales",
        },
    },
    "P-MA07-03-A": {
        "pregunta_id": "P-MA07-03-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Modelo de área para fracción de una fracción",
        "orientacion": (
            "Las columnas muestran 4/5 del terreno con verduras y las filas destacan "
            "2/3 de esa zona con lechugas. Relaciona la zona doble con el terreno total."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de área hace visible el significado de multiplicar fracciones "
            "como intersección de particiones sobre un mismo entero."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "area_producto",
            "columnas": 5,
            "columnas_marcadas": 4,
            "etiqueta_columnas": "4/5 con verduras",
            "filas": 3,
            "filas_marcadas": 2,
            "etiqueta_filas": "2/3 de las verduras (lechugas)",
        },
    },
    # --- Patrones, Álgebra y Funciones (Piloto: 4) ---
    "P-MA01-12-A": {
        "pregunta_id": "P-MA01-12-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza de cubos",
        "orientacion": (
            "Compara los cubos de ambos platillos para descubrir cuántos faltan en el "
            "platillo derecho para quedar a la misma altura."
        ),
        "fundamentacion_pedagogica": (
            "La balanza concreta traduce la noción de igualdad numérica en equilibrio "
            "físico manipulable para 1.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "inclinada_izquierda",
            "izquierdo": {
                "tipo": "cubos",
                "cantidad": 9,
                "etiqueta": "9 cubos",
            },
            "derecho": {
                "tipo": "cubos_con_incognita",
                "cantidad": 6,
                "etiqueta": "6 cubos + ?",
            },
        },
    },
    "P-MA02-12-A": {
        "pregunta_id": "P-MA02-12-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Secuencia numérica paso a paso",
        "orientacion": (
            "Observa cuánto aumenta el número de una tarjeta a la siguiente y aplica "
            "la misma regla en la casilla con signo de interrogación."
        ),
        "fundamentacion_pedagogica": (
            "Separar los términos en tarjetas ordenadas favorece identificar la "
            "regularidad aditiva del patrón numérico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["15", "20", "25", "?", "35", "40"],
            "mostrar_arcos": True,
        },
    },
    "P-MA04-13-A": {
        "pregunta_id": "P-MA04-13-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla Entrada → Salida",
        "orientacion": (
            "Descubre qué operación transforma cada número de Entrada en su Salida "
            "y aplica la misma regla al 7."
        ),
        "fundamentacion_pedagogica": (
            "Organizar los pares ordenados en tabla vertical permite comparar la "
            "regla funcional entre filas sin anticipar la fórmula."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Entrada",
            "encabezado_salida": "Salida",
            "filas": [
                ["2", "8"],
                ["4", "16"],
                ["5", "20"],
                ["7", "?"],
            ],
        },
    },
    "P-MA08-08-A": {
        "pregunta_id": "P-MA08-08-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza en equilibrio para la ecuación",
        "orientacion": (
            "Ambos platillos tienen el mismo valor total: a la izquierda hay dos "
            "grupos iguales de (x + 4) y a la derecha el valor 26."
        ),
        "fundamentacion_pedagogica": (
            "Modelar 2(x + 4) = 26 como dos bloques idénticos en equilibrio apoya "
            "la comprensión estructural de la ecuación lineal."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {
                "tipo": "bloques_algebraicos",
                "grupos": 2,
                "expresion": "x + 4",
                "etiqueta": "2 grupos de (x + 4)",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "26",
                "etiqueta": "Total: 26",
            },
        },
    },
    # --- Espacio, Formas y Transformaciones (Piloto: 4) ---
    "P-MA03-14-A": {
        "pregunta_id": "P-MA03-14-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Cuadrícula de columnas y filas",
        "orientacion": (
            "Ubica primero la letra de la columna donde está la estrella y luego "
            "el número de su fila."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula rotulada concretiza la ubicación espacial por columna y "
            "fila manteniendo la exigencia de escribir la coordenada."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_letras",
            "columnas": ["A", "B", "C", "D"],
            "filas": [1, 2, 3, 4],
            "marcador": {
                "col": "B",
                "fila": 3,
                "simbolo": "estrella",
            },
        },
    },
    "P-MA04-18-A": {
        "pregunta_id": "P-MA04-18-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Cuadrícula para traslación horizontal",
        "orientacion": (
            "Parte desde el vértice marcado en la columna 2, fila 3, y cuenta "
            "4 casillas hacia la derecha en la misma fila."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar el vértice inicial en la cuadrícula apoya el conteo de "
            "desplazamiento horizontal sin marcar la posición final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "traslacion",
            "columnas": 8,
            "filas": 5,
            "punto_inicial": {
                "x": 2,
                "y": 3,
                "etiqueta": "Vértice (col 2, fila 3)",
            },
            "desplazamiento": {
                "dx": 4,
                "dy": 0,
                "etiqueta": "Mover 4 unidades hacia la derecha →",
            },
        },
    },
    "P-MA05-16-A": {
        "pregunta_id": "P-MA05-16-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Primer cuadrante del plano cartesiano",
        "orientacion": (
            "Sigue el recorrido desde el origen (0, 0): primero en horizontal "
            "por el eje X y luego en vertical por el eje Y."
        ),
        "fundamentacion_pedagogica": (
            "El recorrido punteado sobre los ejes X e Y refuerza el orden de las "
            "coordenadas en el primer cuadrante sin escribir el par ordenado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "primer_cuadrante",
            "max_x": 6,
            "max_y": 6,
            "recorrido": {"x": 5, "y": 2},
            "etiqueta_punto": "P",
        },
    },
    "P-MA08-12-A": {
        "pregunta_id": "P-MA08-12-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo rectángulo con sus catetos",
        "orientacion": (
            "Identifica los dos catetos que forman el ángulo recto (90°) y la "
            "hipotenusa opuesta al ángulo recto."
        ),
        "fundamentacion_pedagogica": (
            "Dibujar el triángulo rectángulo con el símbolo de 90° permite distinguir "
            "catetos e hipotenusa antes de aplicar el teorema de Pitágoras."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_rectangulo",
            "cateto_a": "6 cm",
            "cateto_b": "8 cm",
            "hipotenusa": "?",
        },
    },
    # --- Magnitudes y Geometría Métrica (Piloto: 4) ---
    "P-MA03-21-A": {
        "pregunta_id": "P-MA03-21-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cuadrado y su contorno",
        "orientacion": (
            "Un cuadrado tiene sus 4 lados de igual medida. El perímetro corresponde "
            "a todo el contorno de la figura."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los cuatro lados iguales destacados visualmente reduce el error "
            "frecuente de sumar solo dos lados al calcular perímetro."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cuadrado",
            "lado": "3 cm",
            "destacar_contorno": True,
            "mostrar_todos_lados": True,
        },
    },
    "P-MA05-22-A": {
        "pregunta_id": "P-MA05-22-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo con base y altura",
        "orientacion": (
            "Observa la medida de la base y la altura perpendicular marcada con "
            "línea punteada."
        ),
        "fundamentacion_pedagogica": (
            "Identificar gráficamente la altura perpendicular a la base facilita "
            "relacionar los datos geométricos con el cálculo de área."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_base_altura",
            "base": "8 cm",
            "altura": "5 cm",
        },
    },
    "P-MA06-17-A": {
        "pregunta_id": "P-MA06-17-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Ángulos interiores de un triángulo",
        "orientacion": (
            "Observa los dos ángulos interiores conocidos y considera cuánto suman "
            "en total los tres ángulos interiores de cualquier triángulo."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar los dos ángulos dados y la incógnita en los vértices del "
            "triángulo apoya la propiedad de suma de ángulos interiores."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_angulos",
            "angulos": ["50°", "65°", "?"],
        },
    },
    "P-MA07-13-A": {
        "pregunta_id": "P-MA07-13-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Trapecio con bases paralelas y altura",
        "orientacion": (
            "Identifica la base mayor, la base menor y la altura perpendicular "
            "entre ambas bases."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar las dos bases paralelas y la altura perpendicular evita "
            "confundir los lados oblicuos con la altura del trapecio."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "trapecio",
            "base_mayor": "10 cm",
            "base_menor": "6 cm",
            "altura": "5 cm",
        },
    },
    # --- Datos, Estadística y Probabilidad (Piloto: 4) ---
    "P-MA01-20-A": {
        "pregunta_id": "P-MA01-20-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Pictograma de libros leídos",
        "orientacion": (
            "Compara las dos filas alineadas uno a uno para ver cuántos libros "
            "sobran en la fila de Ana respecto de la de Luis."
        ),
        "fundamentacion_pedagogica": (
            "La correspondencia uno a uno en el pictograma apoya la comparación por "
            "diferencia sin realizar la resta por el estudiante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "pictograma",
            "icono": "libro",
            "valor_icono": 1,
            "leyenda": "Clave: 1 dibujo = 1 libro",
            "filas": [
                {"etiqueta": "Ana", "cantidad": 7, "color": "#2563eb"},
                {"etiqueta": "Luis", "cantidad": 4, "color": "#059669"},
            ],
        },
    },
    "P-MA02-22-A": {
        "pregunta_id": "P-MA02-22-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Pictograma con escala",
        "orientacion": (
            "Fíjate en la clave del pictograma: cada dibujo de árbol representa "
            "2 árboles reales."
        ),
        "fundamentacion_pedagogica": (
            "Separar los 4 símbolos y destacar la escala 1:2 favorece la lectura "
            "de pictogramas con valor distinto de 1."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "pictograma",
            "icono": "arbol",
            "valor_icono": 2,
            "leyenda": "Clave: 1 dibujo = 2 árboles",
            "filas": [
                {"etiqueta": "Parque", "cantidad": 4, "color": "#15803d"},
            ],
        },
    },
    "P-MA06-24-A": {
        "pregunta_id": "P-MA06-24-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico circular de preferencias deportivas",
        "orientacion": (
            "Observa qué fracción del círculo ocupa Básquetbol (25 %) respecto "
            "del total de 80 estudiantes."
        ),
        "fundamentacion_pedagogica": (
            "El gráfico circular proporcional hace evidente que 25 % equivale a "
            "un cuarto del total de datos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "circular",
            "total_etiqueta": "Total: 80 estudiantes",
            "sectores": [
                {"etiqueta": "Fútbol", "porcentaje": 50, "color": "#2563eb"},
                {"etiqueta": "Básquetbol", "porcentaje": 25, "color": "#059669"},
                {"etiqueta": "Vóleibol", "porcentaje": 25, "color": "#d97706"},
            ],
        },
    },
    "P-MA08-17-A": {
        "pregunta_id": "P-MA08-17-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de combinaciones de menú",
        "orientacion": (
            "Cada casilla representa una combinación distinta de 1 plato de fondo "
            "con 1 postre."
        ),
        "fundamentacion_pedagogica": (
            "La tabla de doble entrada organiza visualmente el principio multiplicativo "
            "sin numerar ni contar el total de combinaciones."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "doble_entrada",
            "titulo_filas": "Platos de fondo",
            "titulo_columnas": "Postres",
            "filas": ["Plato 1", "Plato 2", "Plato 3"],
            "columnas": ["Postre 1", "Postre 2", "Postre 3", "Postre 4"],
            "texto_celda": "•",
        },
    },
    # =========================================================================
    # LOTE 2 (41 APOYOS IMPLEMENTADOS — FASE 1.2)
    # =========================================================================
    # --- Sentido Numérico y Operaciones (Lote 2: 7 implementados) ---
    "P-MA01-06-A": {
        "pregunta_id": "P-MA01-06-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Marco de 10 para descomponer",
        "orientacion": (
            "El marco completo tiene 10 casillas. Observa las 7 fichas ubicadas "
            "y cuenta cuántas casillas faltan para completar el 10."
        ),
        "fundamentacion_pedagogica": (
            "El marco de 10 (ten-frame) permite visualizar la composición y "
            "descomposición del 10 sin mostrar la cantidad faltante."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "marco_diez",
            "total": 10,
            "llenos": 7,
            "color": "#2563eb",
            "leyenda": "Marco de 10 casillas con 7 fichas",
        },
    },
    "P-MA01-08-A": {
        "pregunta_id": "P-MA01-08-A",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Bloques de 1 decena y 8 unidades",
        "orientacion": (
            "Observa la barra de decena y los cubitos de unidades para formar "
            "el número de dos cifras."
        ),
        "fundamentacion_pedagogica": (
            "Representar concretamene 1 decena y 8 unidades facilita asociar "
            "el agrupamiento en base 10 con la escritura posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {
                    "etiqueta": "1 decena y 8 unidades",
                    "decenas": 1,
                    "unidades": 8,
                    "color": "#2563eb",
                }
            ],
        },
    },
    "P-MA02-11-A": {
        "pregunta_id": "P-MA02-11-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Grupos iguales de lápices",
        "orientacion": (
            "Observa las 4 cajas (filas) con 5 lápices en cada una para hallar "
            "el total mediante suma iterada o multiplicación."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar 4 grupos de 5 elementos conecta la suma repetida con la "
            "idea inicial de multiplicación en 2.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "matriz",
            "filas": 4,
            "columnas": 5,
            "etiqueta_filas": "4 cajas",
            "etiqueta_columnas": "5 lápices por caja",
            "color": "#059669",
        },
    },
    "P-MA03-01-A": {
        "pregunta_id": "P-MA03-01-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Recta numérica con saltos de 4 en 4",
        "orientacion": (
            "Sigue los saltos iguales desde 424 hasta 432 y determina qué número "
            "corresponde al siguiente salto."
        ),
        "fundamentacion_pedagogica": (
            "La recta con saltos constantes de +4 apoya el conteo en intervalos "
            "en el ámbito numérico hasta 1 000."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 420,
            "max": 440,
            "paso_marcas": 4,
            "marcas_etiquetadas": [420, 424, 428, 432, 440],
            "marcas_ocultas": [436],
            "saltos": [
                {"desde": 424, "hasta": 428, "etiqueta": "+4"},
                {"desde": 428, "hasta": 432, "etiqueta": "+4"},
            ],
            "salto_incognita": {
                "desde": 432,
                "hasta": 436,
                "etiqueta": "+4",
                "destino_etiqueta": "?",
            },
        },
    },
    "P-MA03-09-A": {
        "pregunta_id": "P-MA03-09-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Reparto equitativo de galletas",
        "orientacion": (
            "Visualiza las 24 galletas y los 6 grupos vacíos para imaginar cuántas "
            "galletas recibe cada niño en partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el total de 24 objetos y los 6 contenedores vacíos representa "
            "el sentido de reparto de la división sin ejecutarla."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "reparto",
            "total_elementos": 24,
            "cantidad_grupos": 6,
            "etiqueta_total": "24 galletas en total",
            "etiqueta_grupo": "Niño",
            "color": "#d97706",
        },
    },
    "P-MA04-06-A": {
        "pregunta_id": "P-MA04-06-A",
        "tipo_componente": "bloques_valor_posicional",
        "titulo": "Descomposición de 84 para repartir en 4",
        "orientacion": (
            "Observa las 8 decenas y las 4 unidades que forman 84. Piensa cómo "
            "repartir por separado las decenas y las unidades en 4 partes iguales."
        ),
        "fundamentacion_pedagogica": (
            "Descomponer 84 en 8 decenas y 4 unidades con material multibase "
            "andamia la división exacta por valor posicional."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "operacion": "",
            "grupos": [
                {
                    "etiqueta": "Cantidad a repartir en 4 grupos (84)",
                    "decenas": 8,
                    "unidades": 4,
                    "color": "#2563eb",
                }
            ],
        },
    },
    "P-MA05-01-A": {
        "pregunta_id": "P-MA05-01-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de valor posicional hasta millones",
        "orientacion": (
            "Ubica la columna donde se encuentra el dígito 7 dentro de 4 720 500 "
            "para determinar cuántas unidades representa."
        ),
        "fundamentacion_pedagogica": (
            "La tabla posicional ordena las cifras en períodos de millones y miles "
            "para reconocer el valor relativo sin exponer el resultado expandido."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["UMi", "CM", "DM", "UM", "C", "D", "U"],
            "filas": [["4", "7", "2", "0", "5", "0", "0"]],
            "columna_destacada": 1,
            "leyenda": "UMi: Unidad de millón · CM: Centena de mil · DM: Decena de mil · UM: Unidad de mil",
        },
    },
    # --- Racionales, Proporcionalidad y Potencias (Lote 2: 8 implementados) ---
    "P-MA03-11-A": {
        "pregunta_id": "P-MA03-11-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Barra de chocolate dividida en 4 partes",
        "orientacion": (
            "Cuenta cuántas partes iguales forman el chocolate completo y cuántas "
            "partes están marcadas."
        ),
        "fundamentacion_pedagogica": (
            "El modelo lineal parte-todo concretiza la fracción unitaria en 3.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barra_simple",
            "partes_totales": 4,
            "partes_pintadas": 1,
            "color": "#92400e",
            "leyenda": "Chocolate dividido en 4 partes iguales",
        },
    },
    "P-MA04-09-A": {
        "pregunta_id": "P-MA04-09-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Suma de fracciones con igual denominador",
        "orientacion": (
            "Observa las partes pintadas en 3/8 y en 2/8. Todas las partes tienen "
            "el mismo tamaño (octavos)."
        ),
        "fundamentacion_pedagogica": (
            "Comparar barras de igual partición refuerza que al sumar fracciones "
            "homogéneas se juntan las partes manteniendo el mismo denominador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {
                    "etiqueta": "3/8",
                    "partes_totales": 8,
                    "partes_pintadas": 3,
                    "color": "#2563eb",
                },
                {
                    "etiqueta": "2/8",
                    "partes_totales": 8,
                    "partes_pintadas": 2,
                    "color": "#059669",
                },
                {
                    "etiqueta": "Referencia en octavos",
                    "partes_totales": 8,
                    "partes_pintadas": 0,
                    "color": "#94a3b8",
                },
            ],
        },
    },
    "P-MA04-11-A": {
        "pregunta_id": "P-MA04-11-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Cuadrícula de centésimos (100 partes)",
        "orientacion": (
            "El entero está dividido en 100 cuadrados iguales (centésimos) y hay "
            "7 cuadrados pintados. Recuerda la posición de décimos y centésimos."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula de 100 cuadritos distingue visualmente 7 centésimos "
            "de 7 décimos, previniendo el error clásico de escribir 0,7."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_cien",
            "filas": 10,
            "columnas": 10,
            "cuadritos_pintados": 7,
            "color": "#2563eb",
            "leyenda": "7 cuadrados pintados de un total de 100",
        },
    },
    "P-MA05-07-A": {
        "pregunta_id": "P-MA05-07-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Fracción equivalente al subdividir partes",
        "orientacion": (
            "Compara la barra de 2/3 con la barra de abajo dividida en 6 partes "
            "iguales (cada tercio dividido en 2)."
        ),
        "fundamentacion_pedagogica": (
            "Alinear tercios y sextos muestra por qué amplificar por 2 conserva la "
            "misma porción del entero duplicando numerador y denominador."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {
                    "etiqueta": "2/3",
                    "partes_totales": 3,
                    "partes_pintadas": 2,
                    "color": "#2563eb",
                },
                {
                    "etiqueta": "Entero en 6 partes",
                    "partes_totales": 6,
                    "partes_pintadas": 0,
                    "color": "#94a3b8",
                },
            ],
        },
    },
    "P-MA05-08-A": {
        "pregunta_id": "P-MA05-08-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Enteros y partes para 7/4",
        "orientacion": (
            "Observa cuántos enteros completos se llenan con 7 cuartos y cuántos "
            "cuartos quedan en el segundo entero."
        ),
        "fundamentacion_pedagogica": (
            "Representar 7/4 en dos barras divididas en cuartos hace tangible la "
            "conversión de fracción impropia a número mixto."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras_comparadas",
            "barras": [
                {
                    "etiqueta": "Entero 1 (cuartos)",
                    "partes_totales": 4,
                    "partes_pintadas": 4,
                    "color": "#2563eb",
                },
                {
                    "etiqueta": "Entero 2 (cuartos)",
                    "partes_totales": 4,
                    "partes_pintadas": 3,
                    "color": "#059669",
                },
            ],
        },
    },
    "P-MA06-03-A": {
        "pregunta_id": "P-MA06-03-A",
        "tipo_componente": "grupos_concretos",
        "titulo": "Comparación visual de razones",
        "orientacion": (
            "Compara la fila de 4 niñas con la fila de 8 niños para ver cuántos "
            "niños hay por cada niña."
        ),
        "fundamentacion_pedagogica": (
            "Alinear ambos conjuntos de fichas discretas favorece identificar la "
            "relación proporcional simplificada entre ambas cantidades."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "modo": "filas_comparadas",
            "filas": [
                {"etiqueta": "Niñas (4)", "cantidad": 4, "color": "#db2777"},
                {"etiqueta": "Niños (8)", "cantidad": 8, "color": "#2563eb"},
            ],
        },
    },
    "P-MA07-02-A": {
        "pregunta_id": "P-MA07-02-A",
        "tipo_componente": "modelo_fraccion",
        "titulo": "Modelo de área: mitad de 3/5",
        "orientacion": (
            "Las columnas marcan 3/5 del rectángulo y la fila superior toma la "
            "mitad (1/2) de esa parte pintada."
        ),
        "fundamentacion_pedagogica": (
            "El modelo de área bidimensional corresponde exactamente a la situación "
            "del enunciado y muestra las particiones sin revelar la fracción final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "area_producto",
            "columnas": 5,
            "columnas_marcadas": 3,
            "etiqueta_columnas": "3/5 del rectángulo",
            "filas": 2,
            "filas_marcadas": 1,
            "etiqueta_filas": "La mitad (1/2)",
        },
    },
    "P-MA08-04-A": {
        "pregunta_id": "P-MA08-04-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Terreno cuadrado de área conocida",
        "orientacion": (
            "En un cuadrado todos los lados miden lo mismo y su área es lado × lado. "
            "Busca qué medida de lado produce 81 m²."
        ),
        "fundamentacion_pedagogica": (
            "Asociar la raíz cuadrada exacta con el lado de un cuadrado de área "
            "conocida da sentido geométrico a la operación inversa del cuadrado."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cuadrado",
            "lado": "?",
            "etiqueta_interior": "Área = 81 m²",
            "destacar_contorno": True,
            "mostrar_todos_lados": True,
        },
    },
    # --- Patrones, Álgebra y Funciones (Lote 2: 7 implementados) ---
    "P-MA01-11-A": {
        "pregunta_id": "P-MA01-11-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Secuencia pictórica repetitiva",
        "orientacion": (
            "Identifica el bloque de figuras que se repite una y otra vez para "
            "descubrir qué figura corresponde en la casilla con ?."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar los íconos visuales en tarjetas ordenadas ayuda a identificar "
            "el núcleo repetitivo (A-B-B) sin escribir el nombre de la figura."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tarjetas",
            "elementos": ["★", "☾", "☾", "★", "☾", "☾", "★", "?"],
            "mostrar_arcos": False,
        },
    },
    "P-MA02-13-A": {
        "pregunta_id": "P-MA02-13-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Comparación de dos expresiones",
        "orientacion": (
            "Calcula primero el valor de la expresión de la izquierda (8 + 6) "
            "y compáralo con el número de la derecha (15)."
        ),
        "fundamentacion_pedagogica": (
            "Presentar ambos lados en una balanza neutra con signo ? en el centro "
            "organiza la comparación de expresiones sin adelantar la desigualdad."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "comparacion_neutra",
            "izquierdo": {
                "tipo": "bloque_constante",
                "valor": "8 + 6",
                "etiqueta": "Lado izquierdo",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "15",
                "etiqueta": "Lado derecho",
            },
        },
    },
    "P-MA03-13-A": {
        "pregunta_id": "P-MA03-13-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza en equilibrio con incógnita",
        "orientacion": (
            "Ambos platillos valen lo mismo. Descubre qué valor debe tener △ "
            "para que junto con 5 equilibre a 12."
        ),
        "fundamentacion_pedagogica": (
            "La metáfora de equilibrio apoya la resolución de ecuaciones aditivas "
            "de un paso en 3.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {
                "tipo": "bloques_algebraicos",
                "grupos": 1,
                "expresion": "△ + 5",
                "etiqueta": "△ + 5",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "12",
                "etiqueta": "12",
            },
        },
    },
    "P-MA05-14-A": {
        "pregunta_id": "P-MA05-14-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de posición y valor",
        "orientacion": (
            "Observa la relación entre el número de posición y el valor obtenido "
            "para extender la regla hasta la posición 10."
        ),
        "fundamentacion_pedagogica": (
            "Ordenar la sucesión de múltiplos en una tabla Posición → Valor facilita "
            "descubrir la regla multiplicativa general."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Posición",
            "encabezado_salida": "Valor",
            "filas": [
                ["1", "6"],
                ["2", "12"],
                ["3", "18"],
                ["4", "24"],
                ["10", "?"],
            ],
        },
    },
    "P-MA06-09-A": {
        "pregunta_id": "P-MA06-09-A",
        "tipo_componente": "patron_secuencia",
        "titulo": "Tabla de figuras y regla 3n + 2",
        "orientacion": (
            "Revisa cómo la regla 3n + 2 coincide con las figuras 1 a 4 y evalúala "
            "para la figura 10."
        ),
        "fundamentacion_pedagogica": (
            "Estructurar los valores dados junto a la fila incógnita (n = 10) "
            "apoya la sustitución en una expresión general."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_entrada_salida",
            "encabezado_entrada": "Figura (n)",
            "encabezado_salida": "Cuadrados (3n + 2)",
            "filas": [
                ["1", "5"],
                ["2", "8"],
                ["3", "11"],
                ["4", "14"],
                ["10", "?"],
            ],
        },
    },
    "P-MA06-11-A": {
        "pregunta_id": "P-MA06-11-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza para ecuación multiplicativa",
        "orientacion": (
            "Cuatro bloques iguales con valor x equilibran un total de 28. "
            "Piensa cuánto vale cada bloque x."
        ),
        "fundamentacion_pedagogica": (
            "Representar 4x como cuatro bloques idénticos en equilibrio conecta "
            "la ecuación multiplicativa con el reparto equitativo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {
                "tipo": "bloques_algebraicos",
                "grupos": 4,
                "expresion": "x",
                "etiqueta": "4 bloques de x",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "28",
                "etiqueta": "Total: 28",
            },
        },
    },
    "P-MA07-09-A": {
        "pregunta_id": "P-MA07-09-A",
        "tipo_componente": "balanza_igualdad",
        "titulo": "Balanza en equilibrio para 4x - 7 = 25",
        "orientacion": (
            "Ambos lados representan la misma cantidad. Considera primero qué "
            "operación inversa deshace el -7 antes de despejar x."
        ),
        "fundamentacion_pedagogica": (
            "Mantener la estructura de igualdad en dos platillos apoya la "
            "resolución en dos pasos de ecuaciones lineales en 7.º básico."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "estado": "equilibrada",
            "izquierdo": {
                "tipo": "bloques_algebraicos",
                "grupos": 1,
                "expresion": "4x - 7",
                "etiqueta": "4x - 7",
            },
            "derecho": {
                "tipo": "bloque_constante",
                "valor": "25",
                "etiqueta": "25",
            },
        },
    },
    # --- Espacio, Formas y Transformaciones (Lote 2: 6 implementados) ---
    "P-MA04-15-A": {
        "pregunta_id": "P-MA04-15-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Mapa en cuadrícula con orientación Norte",
        "orientacion": (
            "Parte desde la escuela ubicada en C3 y avanza 2 casillas hacia el "
            "Norte (arriba) para leer la coordenada de la plaza."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula A–E × 1–5 con rosa cardinal simple (N ↑) y ubicación "
            "inicial en C3 apoya la lectura de coordenadas absolutas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "cuadricula_letras",
            "columnas": ["A", "B", "C", "D", "E"],
            "filas": [1, 2, 3, 4, 5],
            "marcador": {
                "col": "C",
                "fila": 3,
                "simbolo": "escuela",
            },
            "indicador_norte": True,
        },
    },
    "P-MA06-12-A": {
        "pregunta_id": "P-MA06-12-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Triángulo con medidas de sus lados",
        "orientacion": (
            "Observa cuántos lados tienen la misma medida y cuántos tienen "
            "medida distinta para clasificar el triángulo."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar las longitudes sobre cada lado permite comparar visualmente "
            "la igualdad de lados sin revelar el nombre de la clasificación."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "triangulo_lados",
            "lado_izq": "5 cm",
            "lado_der": "5 cm",
            "base": "8 cm",
        },
    },
    "P-MA06-13-A": {
        "pregunta_id": "P-MA06-13-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Cubo con arista de 4 cm",
        "orientacion": (
            "Un cubo está formado por 6 caras cuadradas iguales. Calcula primero "
            "el área de una cara cuadrada de lado 4 cm."
        ),
        "fundamentacion_pedagogica": (
            "La representación isométrica del cubo con arista rotulada conecta "
            "el cuerpo 3D con sus 6 caras cuadradas congruentes."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "cubo_arista",
            "arista": "4 cm",
        },
    },
    "P-MA07-14-A": {
        "pregunta_id": "P-MA07-14-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Traslación de un punto en el plano cartesiano",
        "orientacion": (
            "Ubica el punto A(-2, 3) y aplica el desplazamiento horizontal (+5 "
            "en X) y vertical (-4 en Y) para hallar la nueva posición."
        ),
        "fundamentacion_pedagogica": (
            "Graficar los cuatro cuadrantes y el punto inicial A(-2, 3) apoya "
            "el trabajo con coordenadas negativas sin dibujar el punto imagen."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -5,
            "max": 5,
            "punto": {"x": -2, "y": 3, "etiqueta": "A(-2, 3)"},
            "leyenda": "Vector de desplazamiento: v = (+5 en X, -4 en Y)",
        },
    },
    "P-MA08-13-A": {
        "pregunta_id": "P-MA08-13-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Reflexión respecto del eje X",
        "orientacion": (
            "Observa la distancia del punto P(4, -3) al eje X destacado. Al "
            "reflejarlo respecto del eje X, queda a la misma distancia al otro lado."
        ),
        "fundamentacion_pedagogica": (
            "Destacar el eje X como eje de simetría junto al punto original "
            "ayuda a identificar qué coordenada conserva o cambia su signo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -5,
            "max": 5,
            "punto": {"x": 4, "y": -3, "etiqueta": "P(4, -3)"},
            "destacar_eje": "x",
            "leyenda": "Eje de reflexión destacado: eje X",
        },
    },
    "P-MA08-14-A": {
        "pregunta_id": "P-MA08-14-A",
        "tipo_componente": "cuadricula_plano",
        "titulo": "Composición de traslación y reflexión",
        "orientacion": (
            "Aplica las transformaciones en orden desde P(1, 2): primero la "
            "traslación v = (3, 1) y luego la reflexión respecto del eje X."
        ),
        "fundamentacion_pedagogica": (
            "Ubicar el punto inicial y destacar el eje de reflexión ordena el "
            "procedimiento de dos pasos sin adelantar las coordenadas finales."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "plano_cartesiano",
            "min": -5,
            "max": 5,
            "punto": {"x": 1, "y": 2, "etiqueta": "P(1, 2)"},
            "destacar_eje": "x",
            "leyenda": "Paso 1: trasladar v = (3, 1) · Paso 2: reflejar en eje X",
        },
    },
    # --- Magnitudes y Geometría Métrica (Lote 2: 6 implementados) ---
    "P-MA03-19-A": {
        "pregunta_id": "P-MA03-19-A",
        "tipo_componente": "recta_numerica",
        "titulo": "Línea de tiempo en años",
        "orientacion": (
            "Observa las marcas de 2016 y 2022 en la línea de tiempo y cuenta "
            "cuántos años transcurrieron entre ambos hitos."
        ),
        "fundamentacion_pedagogica": (
            "La línea de tiempo lineal concreta el cálculo de duración entre dos "
            "años como distancia entre puntos en la recta."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "min": 2015,
            "max": 2023,
            "paso_marcas": 1,
            "marcas_etiquetadas": [2015, 2016, 2018, 2020, 2022, 2023],
            "marcas_ocultas": [],
            "saltos": [
                {"desde": 2016, "hasta": 2022, "etiqueta": "? años"},
            ],
        },
    },
    "P-MA04-23-A": {
        "pregunta_id": "P-MA04-23-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Rectángulo en cuadrícula unitaria",
        "orientacion": (
            "Cada cuadrado interior mide 1 cm × 1 cm (1 cm²). Observa las filas "
            "y columnas que forman el rectángulo de 5 cm por 3 cm."
        ),
        "fundamentacion_pedagogica": (
            "La cuadrícula de 1 cm² vincula la noción concreta de recubrimiento "
            "de superficie con la fórmula de área del rectángulo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulo_cuadriculado",
            "columnas": 5,
            "filas": 3,
            "largo": "5 cm",
            "ancho": "3 cm",
        },
    },
    "P-MA05-21-A": {
        "pregunta_id": "P-MA05-21-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Comparación de rectángulos de igual perímetro",
        "orientacion": (
            "Compara la superficie interior del rectángulo A (6 cm × 2 cm) y del "
            "rectángulo B (4 cm × 4 cm) dibujados a la misma escala."
        ),
        "fundamentacion_pedagogica": (
            "Dibujar ambos rectángulos a igual escala evidencia que figuras con "
            "el mismo perímetro pueden encerrar áreas distintas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "rectangulos_comparados",
            "rect_a": {"etiqueta": "Rectángulo A", "w": 6, "h": 2, "dim": "6 cm × 2 cm"},
            "rect_b": {"etiqueta": "Rectángulo B", "w": 4, "h": 4, "dim": "4 cm × 4 cm"},
        },
    },
    "P-MA06-19-A": {
        "pregunta_id": "P-MA06-19-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Paralelepípedo con sus tres dimensiones",
        "orientacion": (
            "Identifica el largo (5 cm), el ancho (4 cm) y el alto (3 cm) del "
            "paralelepípedo para determinar su volumen."
        ),
        "fundamentacion_pedagogica": (
            "La vista isométrica rotulada facilita reconocer las tres dimensiones "
            "ortogonales involucradas en el volumen del paralelepípedo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "paralelepipedo",
            "largo": "5 cm",
            "ancho": "4 cm",
            "alto": "3 cm",
        },
    },
    "P-MA07-11-A": {
        "pregunta_id": "P-MA07-11-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Círculo con diámetro señalado",
        "orientacion": (
            "El segmento que pasa por el centro es el diámetro (10 cm) y el "
            "borde destacado corresponde al perímetro de la circunferencia."
        ),
        "fundamentacion_pedagogica": (
            "Distinguir visualmente diámetro y contorno ayuda a evitar confundir "
            "diámetro con radio al calcular el perímetro del círculo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "circulo_diametro",
            "diametro": "d = 10 cm",
        },
    },
    "P-MA08-11-A": {
        "pregunta_id": "P-MA08-11-A",
        "tipo_componente": "figura_geometrica",
        "titulo": "Prisma recto de base triangular",
        "orientacion": (
            "Distingue las medidas de la base triangular rectángula (8 cm y 5 cm) "
            "de la altura del prisma (12 cm)."
        ),
        "fundamentacion_pedagogica": (
            "Separar visualmente el área basal triangular de la altura del cuerpo "
            "reduce el error de olvidar dividir por 2 al calcular el área de la base."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "figura": "prisma_triangular",
            "base_tri": "8 cm",
            "altura_tri": "5 cm",
            "altura_prisma": "12 cm",
        },
    },
    # --- Datos, Estadística y Probabilidad (Lote 2: 7 implementados) ---
    "P-MA01-19-A": {
        "pregunta_id": "P-MA01-19-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de conteo con palotes",
        "orientacion": (
            "Cuenta cuidadosamente los palotes de la fila de Plátano en la tabla."
        ),
        "fundamentacion_pedagogica": (
            "Presentar los datos en formato de tabla real de conteo organiza los "
            "palotes sin reemplazarlos por el número final."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Fruta favorita", "Conteo (palotes)"],
            "filas": [
                ["Manzana", "| | | |"],
                ["Plátano", "| | | | | |"],
            ],
        },
    },
    "P-MA02-21-A": {
        "pregunta_id": "P-MA02-21-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico de barras de lanzamientos",
        "orientacion": (
            "Compara la altura de cada barra respecto del eje vertical para "
            "identificar qué resultado salió más veces."
        ),
        "fundamentacion_pedagogica": (
            "Visualizar las barras descritas en el texto permite leer y comparar "
            "frecuencias directamente sobre el eje vertical."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 7,
            "paso_eje": 1,
            "etiqueta_y": "Veces",
            "barras": [
                {"etiqueta": "Dado 3", "valor": 5, "color": "#2563eb"},
                {"etiqueta": "Dado 4", "valor": 6, "color": "#059669"},
                {"etiqueta": "Dado 5", "valor": 4, "color": "#d97706"},
            ],
        },
    },
    "P-MA03-25-A": {
        "pregunta_id": "P-MA03-25-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico de barras con escala de 5 en 5",
        "orientacion": (
            "Lee el valor de cada barra usando la escala de 5 en 5 del eje vertical "
            "y luego compara la diferencia entre ambas."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar explícitamente la escala de 5 en 5 ayuda a interpretar "
            "marcas graduadas en vez de restar solo cantidad de marcas."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 0,
            "eje_max": 35,
            "paso_eje": 5,
            "etiqueta_y": "Libros",
            "barras": [
                {"etiqueta": "Cuentos", "valor": 30, "color": "#2563eb"},
                {"etiqueta": "Cómics", "valor": 20, "color": "#059669"},
            ],
        },
    },
    "P-MA04-27-A": {
        "pregunta_id": "P-MA04-27-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Pictograma de entradas vendidas",
        "orientacion": (
            "Compara los boletos del viernes y del sábado y recuerda que cada "
            "boleto dibujado representa 20 entradas."
        ),
        "fundamentacion_pedagogica": (
            "Alinear los símbolos de ambos días junto a la clave (1 = 20) apoya "
            "la comparación multiplicativa en pictogramas con escala."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "pictograma",
            "icono": "boleto",
            "valor_icono": 20,
            "leyenda": "Clave: 1 dibujo = 20 entradas",
            "filas": [
                {"etiqueta": "Viernes", "cantidad": 5, "color": "#2563eb"},
                {"etiqueta": "Sábado", "cantidad": 8, "color": "#059669"},
            ],
        },
    },
    "P-MA05-26-A": {
        "pregunta_id": "P-MA05-26-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico de línea de temperaturas",
        "orientacion": (
            "Ubica los puntos de Martes y Miércoles en la línea y observa cuánto "
            "subió la temperatura entre esos dos días."
        ),
        "fundamentacion_pedagogica": (
            "El gráfico de línea muestra la variación temporal entre días "
            "consecutivos para leer aumentos y descensos."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "linea",
            "eje_min": 10,
            "eje_max": 24,
            "paso_eje": 2,
            "etiqueta_y": "°C",
            "puntos": [
                {"etiqueta": "Lun", "valor": 14},
                {"etiqueta": "Mar", "valor": 16},
                {"etiqueta": "Mié", "valor": 22},
                {"etiqueta": "Jue", "valor": 20},
            ],
        },
    },
    "P-MA07-16-A": {
        "pregunta_id": "P-MA07-16-A",
        "tipo_componente": "tabla_datos",
        "titulo": "Tabla de frecuencias absolutas",
        "orientacion": (
            "Relaciona la frecuencia absoluta de quienes estudian 2 horas con "
            "el total de 20 estudiantes para expresarla como porcentaje."
        ),
        "fundamentacion_pedagogica": (
            "Organizar las frecuencias y el total en tabla facilita construir "
            "la razón parte/total antes de convertirla a porcentaje."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "tabla_simple",
            "encabezados": ["Horas de estudio", "Frecuencia absoluta"],
            "filas": [
                ["1 hora", "4"],
                ["2 horas", "8"],
                ["3 horas", "6"],
                ["4 horas", "2"],
                ["Total", "20"],
            ],
        },
    },
    "P-MA08-16-A": {
        "pregunta_id": "P-MA08-16-A",
        "tipo_componente": "grafico_datos",
        "titulo": "Gráfico de barras de comparación de marcas",
        "orientacion": (
            "Observa atentamente en qué número comienza el eje vertical y cómo "
            "esa escala afecta la apariencia de las dos barras."
        ),
        "fundamentacion_pedagogica": (
            "Mostrar el gráfico con el eje vertical iniciado en 96 permite analizar "
            "críticamente la distorsión visual descrita sin nombrar el sesgo."
        ),
        "estado_revision": "implementado",
        "parametros": {
            "variante": "barras",
            "eje_min": 96,
            "eje_max": 101,
            "paso_eje": 1,
            "etiqueta_y": "Ventas",
            "barras": [
                {"etiqueta": "Marca A", "valor": 98, "color": "#2563eb"},
                {"etiqueta": "Marca B", "valor": 100, "color": "#dc2626"},
            ],
        },
    },
}

# Preguntas revisadas explícitamente que NO requieren apoyo visual porque un
# esquema gráfico sería artificial o distorsionaría/revelaría la habilidad evaluada.
PREGUNTAS_SIN_APOYO: dict[str, dict] = {
    "P-MA02-02-A": {
        "pregunta_id": "P-MA02-02-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa la transcodificación directa de escritura en palabras ('setenta y seis') "
            "a dígitos; un apoyo visual numérico alteraría la habilidad evaluada o filtraría la cifra."
        ),
    },
    "P-MA07-06-A": {
        "pregunta_id": "P-MA07-06-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa traducción directa de lenguaje natural a expresión algebraica; "
            "una representación simbólica intermedia adelantaría la estructura de la respuesta."
        ),
    },
    "P-MA01-13-A": {
        "pregunta_id": "P-MA01-13-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión literal de relaciones espaciales básicas (izquierda, medio, derecha) "
            "dadas explícitamente en el texto; dibujar la fila rotulada mostraría directamente la respuesta."
        ),
    },
    "P-MA02-15-A": {
        "pregunta_id": "P-MA02-15-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa identificar el nombre de una figura 2D a partir de sus atributos (3 lados y 3 vértices); "
            "mostrar la figura dibujada trivializaría el ítem sin aportar andamiaje pertinente."
        ),
    },
    "P-MA01-17-A": {
        "pregunta_id": "P-MA01-17-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa secuencia temporal cotidiana de los días de la semana; una tira ordenada "
            "con los días junto a 'miércoles' expondría de inmediato la respuesta."
        ),
    },
    "P-MA02-19-A": {
        "pregunta_id": "P-MA02-19-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa criterio conceptual para elegir la unidad de longitud adecuada (cm vs m) "
            "respecto de un objeto cotidiano conocido; no requiere esquema gráfico adicional."
        ),
    },
    "P-MA08-15-A": {
        "pregunta_id": "P-MA08-15-A",
        "estado_revision": "no_requiere_apoyo",
        "fundamentacion_pedagogica": (
            "Evalúa comprensión conceptual directa de la definición de percentil 75; "
            "un gráfico rotulado con el porcentaje equivalente revelaría la respuesta."
        ),
    },
}

# Integración automática de los sublotes de la Fase 1.3 y Fase 1.4 sin alterar registros previos.
CATALOGO_APOYOS.update(APOYOS_FASE_13)
PREGUNTAS_SIN_APOYO.update(SIN_APOYO_FASE_13)
CATALOGO_APOYOS.update(APOYOS_FASE_14)
PREGUNTAS_SIN_APOYO.update(SIN_APOYO_FASE_14)
CATALOGO_APOYOS.update(APOYOS_FASE_15)
PREGUNTAS_SIN_APOYO.update(SIN_APOYO_FASE_15)


def obtener_apoyo_pregunta(pregunta_id: str) -> dict | None:
    """Devuelve una copia del apoyo determinista para `pregunta_id`, o None si no existe."""
    if not pregunta_id:
        return None
    apoyo = CATALOGO_APOYOS.get(pregunta_id.strip())
    if apoyo is None:
        return None
    return deepcopy(apoyo)


def listar_apoyos_disponibles() -> dict[str, dict]:
    """Devuelve una copia del catálogo completo de apoyos pedagógicos implementados."""
    return deepcopy(CATALOGO_APOYOS)


def obtener_resumen_cobertura() -> dict:
    """Calcula el conteo real de preguntas del banco según su estado de revisión."""
    conteos = {estado: 0 for estado in ESTADOS_REVISION_VALIDOS}
    for preg in BANCO_PREGUNTAS:
        pid = preg["id"]
        if pid in CATALOGO_APOYOS:
            estado = CATALOGO_APOYOS[pid].get("estado_revision", "implementado")
        elif pid in PREGUNTAS_SIN_APOYO:
            estado = PREGUNTAS_SIN_APOYO[pid].get("estado_revision", "no_requiere_apoyo")
        else:
            estado = "pendiente"
        conteos[estado] = conteos.get(estado, 0) + 1

    return {
        "total_preguntas": len(BANCO_PREGUNTAS),
        "implementados": conteos["implementado"] + conteos["revisado"] + conteos["requiere_correccion"],
        "por_estado": conteos,
    }


def construir_catalogo_revision_docente() -> dict:
    """Construye la vista completa de solo lectura de las 364 preguntas para el Panel Docente.

    Incluye respuesta esperada exclusivamente para revisión docente, metadatos
    curriculares, estado de revisión y el mismo objeto `apoyo` que consume la
    evaluación estudiantil.
    """
    preguntas_revision: list[dict] = []
    for preg in BANCO_PREGUNTAS:
        pid = preg["id"]
        ficha_oa = MAPA_CURRICULAR.get(preg["oa"], {})
        familia_id = preg["familia_principal"]
        familia_nombre = FAMILIAS_SIGRA.get(familia_id, {}).get("nombre", familia_id)

        apoyo = obtener_apoyo_pregunta(pid)
        sin_apoyo = PREGUNTAS_SIN_APOYO.get(pid)

        if apoyo is not None:
            estado = apoyo.get("estado_revision", "implementado")
            tipo_componente = apoyo.get("tipo_componente")
            tipo_etiqueta = ETIQUETAS_TIPO_COMPONENTE.get(tipo_componente, tipo_componente)
            fundamentacion = apoyo.get("fundamentacion_pedagogica", "")
        elif sin_apoyo is not None:
            estado = sin_apoyo.get("estado_revision", "no_requiere_apoyo")
            tipo_componente = None
            tipo_etiqueta = "No requiere apoyo"
            fundamentacion = sin_apoyo.get("fundamentacion_pedagogica", "")
        else:
            estado = "pendiente"
            tipo_componente = None
            tipo_etiqueta = "Sin apoyo implementado"
            fundamentacion = "Pendiente de revisión pedagógica."

        preguntas_revision.append(
            {
                "pregunta_id": pid,
                "oa": preg["oa"],
                "curso": preg["curso_oa"],
                "variante": preg["variante"],
                "familia_id": familia_id,
                "familia_nombre": familia_nombre,
                "habilidad": ficha_oa.get("habilidad", ""),
                "enunciado": preg["enunciado"],
                "respuesta_esperada": preg["respuesta_modelo"],
                "tipo_componente": tipo_componente,
                "tipo_apoyo_etiqueta": tipo_etiqueta,
                "estado_revision": estado,
                "estado_etiqueta": ETIQUETAS_ESTADO_REVISION.get(estado, estado),
                "fundamentacion_pedagogica": fundamentacion,
                "apoyo": apoyo,
                "apoyo_auditivo": obtener_apoyo_auditivo_pregunta(pid),
                "apoyo_segmentacion": obtener_segmentacion_pregunta(pid),
                "modalidades_respuesta": obtener_modalidades_pregunta(pid),
            }
        )

    return {
        "resumen": obtener_resumen_cobertura(),
        "familias": [
            {"id": fid, "nombre": fdata["nombre"]}
            for fid, fdata in FAMILIAS_SIGRA.items()
        ],
        "tipos_componente": [
            {"id": tid, "nombre": ETIQUETAS_TIPO_COMPONENTE[tid]}
            for tid in sorted(TIPOS_COMPONENTE_VALIDOS)
        ],
        "estados_revision": [
            {"id": eid, "nombre": ETIQUETAS_ESTADO_REVISION[eid]}
            for eid in ESTADOS_REVISION_VALIDOS
        ],
        "preguntas": preguntas_revision,
    }


def _extraer_textos_visibles(valor: object) -> list[str]:
    """Extrae recursivamente cadenas visibles de título, orientación y etiquetas."""
    textos: list[str] = []
    if isinstance(valor, str):
        textos.append(valor)
    elif isinstance(valor, list):
        for item in valor:
            textos.extend(_extraer_textos_visibles(item))
    elif isinstance(valor, dict):
        for clave, item in valor.items():
            # Los identificadores técnicos y colores no son texto pedagógico.
            if clave in {
                "pregunta_id",
                "tipo_componente",
                "variante",
                "figura",
                "modo",
                "icono",
                "color",
                "estado",
                "destacar_eje",
                "simbolo",
            }:
                continue
            textos.extend(_extraer_textos_visibles(item))
    return textos


def _contiene_token_respuesta(texto: str, respuesta_norm: str) -> bool:
    """Comprueba si `respuesta_norm` aparece como token independiente en `texto`."""
    if not respuesta_norm:
        return False
    texto_norm = normalizar_respuesta(texto)
    patron = rf"(?<![a-z0-9/,\-]){re.escape(respuesta_norm)}(?![a-z0-9/,]|(?:\.\d))"
    return bool(re.search(patron, texto_norm))


def validar_catalogo_apoyos() -> list[str]:
    """Valida integridad estructural, vínculo con el banco y no filtración de respuesta.

    Devuelve una lista de errores encontrados (vacía si todo es coherente).
    """
    errores: list[str] = []

    solapados = set(CATALOGO_APOYOS.keys()) & set(PREGUNTAS_SIN_APOYO.keys())
    if solapados:
        errores.append(f"IDs duplicados entre apoyo y sin_apoyo: {sorted(solapados)}")

    for pid, registro in PREGUNTAS_SIN_APOYO.items():
        if pid not in INDICE_PREGUNTAS:
            errores.append(f"{pid} (sin_apoyo): no existe en BANCO_PREGUNTAS.")
        if registro.get("estado_revision") != "no_requiere_apoyo":
            errores.append(f"{pid} (sin_apoyo): estado_revision debe ser 'no_requiere_apoyo'.")
        if not registro.get("fundamentacion_pedagogica"):
            errores.append(f"{pid} (sin_apoyo): falta fundamentacion_pedagogica.")

    for pid, apoyo in CATALOGO_APOYOS.items():
        if apoyo.get("pregunta_id") != pid:
            errores.append(f"{pid}: pregunta_id interno no coincide con la clave.")
        pregunta = INDICE_PREGUNTAS.get(pid)
        if pregunta is None:
            errores.append(f"{pid}: no existe en BANCO_PREGUNTAS.")
            continue
        tipo = apoyo.get("tipo_componente")
        if tipo not in TIPOS_COMPONENTE_VALIDOS:
            errores.append(f"{pid}: tipo_componente inválido '{tipo}'.")
        estado = apoyo.get("estado_revision")
        if estado not in ESTADOS_REVISION_VALIDOS or estado in {"pendiente", "no_requiere_apoyo"}:
            errores.append(f"{pid}: estado_revision inválido para apoyo implementado '{estado}'.")
        if not apoyo.get("titulo") or not apoyo.get("orientacion") or not apoyo.get("fundamentacion_pedagogica"):
            errores.append(f"{pid}: falta título, orientación o fundamentación pedagógica.")
        if not isinstance(apoyo.get("parametros"), dict) or not apoyo["parametros"]:
            errores.append(f"{pid}: parámetros vacíos o inválidos.")

        # Verificamos que título, orientación y etiquetas no filtren la respuesta esperada
        # (salvo que la propia respuesta ya sea un dato explícito del enunciado).
        resp_norm = normalizar_respuesta(pregunta["respuesta_modelo"])
        enunciado_norm = normalizar_respuesta(pregunta["enunciado"])
        dato_en_enunciado = _contiene_token_respuesta(enunciado_norm, resp_norm)
        if not dato_en_enunciado:
            for campo in ("titulo", "orientacion"):
                if _contiene_token_respuesta(str(apoyo.get(campo, "")), resp_norm):
                    errores.append(
                        f"{pid}: el campo '{campo}' podría revelar la respuesta '{pregunta['respuesta_modelo']}'."
                    )
            for texto in _extraer_textos_visibles(apoyo.get("parametros", {})):
                if _contiene_token_respuesta(texto, resp_norm):
                    errores.append(
                        f"{pid}: etiqueta '{texto}' podría revelar la respuesta '{pregunta['respuesta_modelo']}'."
                    )

    return errores
