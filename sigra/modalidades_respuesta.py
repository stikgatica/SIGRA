"""Catálogo independiente de modalidades alternativas de respuesta para SIGRA (Fase 2.3).

Vincula preguntas reales del banco con modalidades de respuesta pertinentes sin
modificar el mapa curricular, el banco de preguntas ni las reglas de corrección.
Cada modalidad produce una representación equivalente compatible con el flujo
original de envío (`#input-respuesta` -> `evaluar_respuesta`).
"""

from __future__ import annotations

from copy import deepcopy

from sigra.banco_preguntas import INDICE_PREGUNTAS, normalizar_respuesta
from sigra.modalidades_respuesta_cierre import (
    PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA,
    construir_modalidades_cierre,
)
from sigra.modalidades_respuesta_lotes import MODALIDADES_LOTES_AMPLIADOS

MODALIDADES_VALIDAS: frozenset[str] = frozenset(
    {
        "teclado_matematico",
        "seleccion_representaciones",
        "construccion_manipulativa",
        "ordenamiento_interactivo",
    }
)

ETIQUETAS_MODALIDAD: dict[str, str] = {
    "teclado_matematico": "Teclado matemático",
    "seleccion_representaciones": "Selección de opciones",
    "construccion_manipulativa": "Construir respuesta",
    "ordenamiento_interactivo": "Ordenar elementos",
}

# Piloto inicial de 24 preguntas reales distribuidas en las 4 modalidades,
# cubriendo los 8 niveles (1.º a 8.º) y las 6 familias diagnósticas.
CATALOGO_MODALIDADES: dict[str, dict] = {
    # =========================================================================
    # A. Teclado matemático digital (9 preguntas)
    # =========================================================================
    "P-MA04-04-A": {
        "pregunta_id": "P-MA04-04-A",
        "fundamentacion": "Teclado numérico táctil para ingresar el resultado (incluye 0) sin barreras de escritura.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA04-12-A": {
        "pregunta_id": "P-MA04-12-A",
        "fundamentacion": "Teclado matemático con coma decimal para ingresar la suma de decimales.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": [","]},
        ],
    },
    "P-MA05-16-A": {
        "pregunta_id": "P-MA05-16-A",
        "fundamentacion": "Teclado con paréntesis y coma para facilitar la escritura del par ordenado (x, y).",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["(", ",", " ", ")"]},
        ],
    },
    "P-MA06-04-A": {
        "pregunta_id": "P-MA06-04-A",
        "fundamentacion": "Teclado matemático con símbolo % para responder porcentajes.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["%"]},
        ],
    },
    "P-MA07-01-A": {
        "pregunta_id": "P-MA07-01-A",
        "fundamentacion": "Teclado matemático con signo negativo para operar con números enteros.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["-"]},
        ],
    },
    "P-MA07-01-B": {
        "pregunta_id": "P-MA07-01-B",
        "fundamentacion": "Teclado matemático con signo negativo para temperaturas bajo cero.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["-"]},
        ],
    },
    "P-MA07-14-A": {
        "pregunta_id": "P-MA07-14-A",
        "fundamentacion": "Teclado con paréntesis, coma y signo negativo para coordenadas en el plano cartesiano.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]},
        ],
    },
    "P-MA08-03-A": {
        "pregunta_id": "P-MA08-03-A",
        "fundamentacion": "Teclado matemático con tecla de potencia (^) para evitar dificultad de escritura del acento circunflejo.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["^"]},
        ],
    },
    "P-MA08-08-A": {
        "pregunta_id": "P-MA08-08-A",
        "fundamentacion": "Teclado matemático con signo negativo para ingresar la solución de la ecuación.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["-"]},
        ],
    },
    # =========================================================================
    # B. Selección de representaciones — SOLO opciones explícitas del enunciado (6)
    # =========================================================================
    "P-MA01-05-A": {
        "pregunta_id": "P-MA01-05-A",
        "fundamentacion": "Permite seleccionar entre las tres estimaciones explícitas del enunciado (4, 10 o 20) sin inventar distractores.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "4 bolitas", "valor": "4"},
                    {"etiqueta": "10 bolitas", "valor": "10"},
                    {"etiqueta": "20 bolitas", "valor": "20"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-13-A": {
        "pregunta_id": "P-MA02-13-A",
        "fundamentacion": "Permite seleccionar directamente entre los tres símbolos de relación explícitos (=, > o <).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "=", "sub": "Igual", "valor": "="},
                    {"etiqueta": ">", "sub": "Mayor que", "valor": ">"},
                    {"etiqueta": "<", "sub": "Menor que", "valor": "<"},
                ],
            },
        ],
    },
    "P-MA05-21-A": {
        "pregunta_id": "P-MA05-21-A",
        "fundamentacion": "Permite seleccionar una de las tres opciones explícitas del enunciado (A, B o igual área).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Rectángulo A", "sub": "6 cm × 2 cm", "valor": "A"},
                    {"etiqueta": "Rectángulo B", "sub": "4 cm × 4 cm", "valor": "B"},
                    {"etiqueta": "Igual área", "sub": "Misma superficie", "valor": "igual área"},
                ],
            },
        ],
    },
    "P-MA05-24-A": {
        "pregunta_id": "P-MA05-24-A",
        "fundamentacion": "Permite elegir entre las cuatro categorías cualitativas dadas explícitamente en el enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Seguro", "valor": "seguro"},
                    {"etiqueta": "Posible", "valor": "posible"},
                    {"etiqueta": "Poco posible", "valor": "poco posible"},
                    {"etiqueta": "Imposible", "valor": "imposible"},
                ],
            },
        ],
    },
    "P-MA06-12-A": {
        "pregunta_id": "P-MA06-12-A",
        "fundamentacion": "Permite seleccionar entre las tres clasificaciones explícitas (equilátero, isósceles o escaleno) reduciendo barreras ortográficas.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Equilátero", "valor": "equilátero"},
                    {"etiqueta": "Isósceles", "valor": "isósceles"},
                    {"etiqueta": "Escaleno", "valor": "escaleno"},
                ],
            },
        ],
    },
    "P-MA08-16-A": {
        "pregunta_id": "P-MA08-16-A",
        "fundamentacion": "Permite seleccionar entre las dos opciones explícitas del enunciado (eje truncado o datos falsos).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Eje truncado", "valor": "eje truncado"},
                    {"etiqueta": "Datos falsos", "valor": "datos falsos"},
                ],
            },
        ],
    },
    # =========================================================================
    # C. Construcción manipulativa (6 preguntas: fichas, bloques D/U, fracciones)
    # =========================================================================
    "P-MA01-06-A": {
        "pregunta_id": "P-MA01-06-A",
        "fundamentacion": "Permite construir la parte faltante agregando o quitando fichas en un marco de 10.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-08-A": {
        "pregunta_id": "P-MA01-08-A",
        "fundamentacion": (
            "Solo teclado numérico táctil: se excluye construcción con bloques D/U porque "
            "traduciría automáticamente '1 decena y 8 unidades' a 18, alterando la habilidad de composición posicional."
        ),
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-12-A": {
        "pregunta_id": "P-MA01-12-A",
        "fundamentacion": "Permite construir la cantidad de cubos a agregar mediante fichas manipulables.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-09-A": {
        "pregunta_id": "P-MA02-09-A",
        "fundamentacion": "Permite construir el total sumado usando bloques de decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 9, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA03-11-A": {
        "pregunta_id": "P-MA03-11-A",
        "fundamentacion": (
            "Solo teclado matemático con '/': se excluye barra fraccionaria construible porque "
            "calcar el dibujo del apoyo visual escribiría '1/4' automáticamente, alterando la escritura simbólica a/b."
        ),
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA04-08-A": {
        "pregunta_id": "P-MA04-08-A",
        "fundamentacion": (
            "Solo teclado matemático con '/': se excluye barra fraccionaria construible porque "
            "calcar las 5 partes de 8 escribiría '5/8' automáticamente, alterando la escritura simbólica a/b."
        ),
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    # =========================================================================
    # D. Ordenamiento interactivo accesible (3 preguntas)
    # =========================================================================
    "P-MA01-04-B": {
        "pregunta_id": "P-MA01-04-B",
        "fundamentacion": "Permite ordenar los números 18, 7 y 13 con botones accesibles y usar el primer elemento ordenado como respuesta.",
        "modalidades": [
            {
                "tipo": "ordenamiento_interactivo",
                "elementos": ["18", "7", "13"],
                "modo_salida": "primero",
                "indicacion": "Ordena de menor a mayor con ← y →; la respuesta tomará el primer número.",
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA03-24-B": {
        "pregunta_id": "P-MA03-24-B",
        "fundamentacion": "Permite ordenar los puntajes 9, 3, 11, 5 y 8 con botones accesibles y generar 'menor y mayor'.",
        "modalidades": [
            {
                "tipo": "ordenamiento_interactivo",
                "elementos": ["9", "3", "11", "5", "8"],
                "modo_salida": "extremos",
                "indicacion": "Ordena de menor a mayor con ← y →; la respuesta tomará el primero y el último.",
            },
            {"tipo": "teclado_matematico", "teclas_extra": [" y "]},
        ],
    },
    "P-MA07-16-B": {
        "pregunta_id": "P-MA07-16-B",
        "fundamentacion": "Permite ordenar los 5 datos (9, 3, 11, 5, 7) con botones accesibles y tomar el valor central (mediana).",
        "modalidades": [
            {
                "tipo": "ordenamiento_interactivo",
                "elementos": ["9", "3", "11", "5", "7"],
                "modo_salida": "centro",
                "indicacion": "Ordena de menor a mayor con ← y →; la respuesta tomará el valor central.",
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    # =========================================================================
    # SUBLOTE 2 (24 preguntas adicionales — auditadas por concordancia de habilidad)
    # =========================================================================
    # --- Construcción manipulativa en operaciones (8 preguntas) ---
    "P-MA04-09-A": {
        "pregunta_id": "P-MA04-09-A",
        "fundamentacion": "Requiere operar 3/8 + 2/8 para construir la fracción resultante en la barra (no calca el apoyo visual).",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA04-09-B": {
        "pregunta_id": "P-MA04-09-B",
        "fundamentacion": "Requiere restar 5/6 - 2/6 y construir la fracción resultante (3/6 o equivalente 1/2).",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA05-09-A": {
        "pregunta_id": "P-MA05-09-A",
        "fundamentacion": "Requiere sumar fracciones heterogéneas (1/2 + 1/4) hallando partición común para construir 3/4.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA05-13-A": {
        "pregunta_id": "P-MA05-13-A",
        "fundamentacion": "Requiere sumar 1/2 + 1/6 en contexto para construir la fracción total (4/6 o 2/3).",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA01-12-B": {
        "pregunta_id": "P-MA01-12-B",
        "fundamentacion": "Requiere deducir el sumando faltante en 6 + ? = 10 y construir la cantidad con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-20-A": {
        "pregunta_id": "P-MA01-20-A",
        "fundamentacion": "Requiere calcular la diferencia entre 7 y 4 libros del pictograma y construir esa diferencia con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-09-A": {
        "pregunta_id": "P-MA01-09-A",
        "fundamentacion": "Requiere sumar 7 + 5 y reagrupar el total en 1 decena y 2 unidades con bloques.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-10-B": {
        "pregunta_id": "P-MA02-10-B",
        "fundamentacion": "Requiere calcular el término faltante (24 + ? = 39) y construir el resultado con decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    # --- Ordenamiento interactivo accesible (1 pregunta) ---
    "P-MA03-03-B": {
        "pregunta_id": "P-MA03-03-B",
        "fundamentacion": "Permite ordenar 680, 618 y 608 de menor a mayor con botones accesibles y tomar el menor.",
        "modalidades": [
            {
                "tipo": "ordenamiento_interactivo",
                "elementos": ["680", "618", "608"],
                "modo_salida": "primero",
                "indicacion": "Ordena de menor a mayor con ← y →; la respuesta tomará el número menor.",
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    # --- Selección de representaciones — solo opciones explícitas del enunciado (9 preguntas) ---
    "P-MA01-15-A": {
        "pregunta_id": "P-MA01-15-A",
        "fundamentacion": "Permite seleccionar entre las dos opciones explícitas del enunciado (recta o curva).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Recta", "valor": "recta"},
                    {"etiqueta": "Curva", "valor": "curva"},
                ],
            },
        ],
    },
    "P-MA02-16-B": {
        "pregunta_id": "P-MA02-16-B",
        "fundamentacion": "Permite seleccionar entre las dos opciones explícitas del enunciado (paralelepípedo o esfera).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Paralelepípedo", "valor": "paralelepípedo"},
                    {"etiqueta": "Esfera", "valor": "esfera"},
                ],
            },
        ],
    },
    "P-MA02-19-A": {
        "pregunta_id": "P-MA02-19-A",
        "fundamentacion": "Permite seleccionar entre las dos unidades explícitas del enunciado (cm o m).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Centímetros (cm)", "valor": "cm"},
                    {"etiqueta": "Metros (m)", "valor": "m"},
                ],
            },
        ],
    },
    "P-MA03-17-A": {
        "pregunta_id": "P-MA03-17-A",
        "fundamentacion": "Permite seleccionar entre los tres movimientos explícitos del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Traslación", "valor": "traslación"},
                    {"etiqueta": "Reflexión", "valor": "reflexión"},
                    {"etiqueta": "Rotación", "valor": "rotación"},
                ],
            },
        ],
    },
    "P-MA04-17-A": {
        "pregunta_id": "P-MA04-17-A",
        "fundamentacion": "Permite seleccionar entre las dos letras explícitas del enunciado (A o F).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Letra A", "valor": "A"},
                    {"etiqueta": "Letra F", "valor": "F"},
                ],
            },
        ],
    },
    "P-MA05-17-A": {
        "pregunta_id": "P-MA05-17-A",
        "fundamentacion": "Permite seleccionar entre las dos relaciones geométricas explícitas del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Paralelos", "valor": "paralelos"},
                    {"etiqueta": "Perpendiculares", "valor": "perpendiculares"},
                ],
            },
        ],
    },
    "P-MA05-24-B": {
        "pregunta_id": "P-MA05-24-B",
        "fundamentacion": "Permite seleccionar entre las tres categorías explícitas del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Seguro", "valor": "seguro"},
                    {"etiqueta": "Poco posible", "valor": "poco posible"},
                    {"etiqueta": "Imposible", "valor": "imposible"},
                ],
            },
        ],
    },
    "P-MA06-15-A": {
        "pregunta_id": "P-MA06-15-A",
        "fundamentacion": "Permite seleccionar entre las cinco clasificaciones de ángulos explícitas del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Agudo", "valor": "agudo"},
                    {"etiqueta": "Recto", "valor": "recto"},
                    {"etiqueta": "Obtuso", "valor": "obtuso"},
                    {"etiqueta": "Extendido", "valor": "extendido"},
                    {"etiqueta": "Completo", "valor": "completo"},
                ],
            },
        ],
    },
    "P-MA07-17-B": {
        "pregunta_id": "P-MA07-17-B",
        "fundamentacion": "Permite seleccionar entre las dos medidas estadísticas explícitas del enunciado (media o mediana).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Media", "valor": "media"},
                    {"etiqueta": "Mediana", "valor": "mediana"},
                ],
            },
        ],
    },
    # --- Teclado matemático digital (6 preguntas) ---
    "P-MA05-16-B": {
        "pregunta_id": "P-MA05-16-B",
        "fundamentacion": "Teclado matemático con paréntesis y coma para facilitar el formato de coordenada (x, y).",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["(", ",", " ", ")"]},
        ],
    },
    "P-MA06-04-B": {
        "pregunta_id": "P-MA06-04-B",
        "fundamentacion": "Teclado matemático con símbolo % para responder porcentajes.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["%"]},
        ],
    },
    "P-MA06-06-A": {
        "pregunta_id": "P-MA06-06-A",
        "fundamentacion": "Teclado matemático con barra fraccionaria y espacio para responder como número mixto o fracción impropia.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": [" ", "/"]},
        ],
    },
    "P-MA06-08-A": {
        "pregunta_id": "P-MA06-08-A",
        "fundamentacion": "Teclado matemático con barra fraccionaria para escribir el resultado de la resta de números mixtos.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA08-13-B": {
        "pregunta_id": "P-MA08-13-B",
        "fundamentacion": "Teclado matemático con paréntesis, signo negativo y coma para coordenadas rotadas.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]},
        ],
    },
    "P-MA08-14-A": {
        "pregunta_id": "P-MA08-14-A",
        "fundamentacion": "Teclado matemático con paréntesis, signo negativo y coma para composición de transformaciones.",
        "modalidades": [
            {"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]},
        ],
    },
}

CATALOGO_MODALIDADES.update(MODALIDADES_LOTES_AMPLIADOS)
CATALOGO_MODALIDADES.update(construir_modalidades_cierre(set(CATALOGO_MODALIDADES.keys())))


def obtener_modalidades_pregunta(pregunta_id: str) -> dict | None:
    """Devuelve las modalidades alternativas compatibles para `pregunta_id`, o None."""
    pid = (pregunta_id or "").strip()
    reg = CATALOGO_MODALIDADES.get(pid)
    if reg is None:
        return None
    copia = deepcopy(reg)
    for mod in copia["modalidades"]:
        mod["etiqueta"] = ETIQUETAS_MODALIDAD.get(mod["tipo"], mod["tipo"])
    return copia


def listar_modalidades_disponibles() -> dict[str, dict]:
    """Devuelve copia del catálogo completo de modalidades alternativas."""
    return {pid: obtener_modalidades_pregunta(pid) for pid in CATALOGO_MODALIDADES}


def validar_catalogo_modalidades() -> list[str]:
    """Valida integridad, no invención de distractores y compatibilidad con el banco."""
    errores: list[str] = []
    for pid, reg in CATALOGO_MODALIDADES.items():
        preg = INDICE_PREGUNTAS.get(pid)
        if preg is None:
            errores.append(f"{pid}: no existe en BANCO_PREGUNTAS.")
            continue
        mods = reg.get("modalidades") or []
        if not mods:
            errores.append(f"{pid}: lista de modalidades vacía.")
            continue

        enunciado_norm = normalizar_respuesta(preg["enunciado"])
        validas_norm = {normalizar_respuesta(v) for v in preg["respuestas_validas"]}

        for mod in mods:
            tipo = mod.get("tipo")
            if tipo not in MODALIDADES_VALIDAS:
                errores.append(f"{pid}: modalidad inválida '{tipo}'.")
                continue

            if tipo == "seleccion_representaciones":
                opciones = mod.get("opciones") or []
                if len(opciones) < 2:
                    errores.append(f"{pid}: selección requiere al menos 2 opciones.")
                # Al menos una opción debe ser válida en el banco original.
                valores = {normalizar_respuesta(op["valor"]) for op in opciones}
                if not (valores & validas_norm):
                    errores.append(f"{pid}: ninguna opción de selección coincide con respuestas_validas.")
                # Verificar que los valores provienen explícitamente del enunciado (cero distractores inventados).
                for op in opciones:
                    val_norm = normalizar_respuesta(op["valor"])
                    if val_norm not in enunciado_norm:
                        errores.append(f"{pid}: opción '{op['valor']}' no aparece explícitamente en el enunciado.")

            if tipo == "ordenamiento_interactivo":
                elems = mod.get("elementos") or []
                if len(elems) < 3:
                    errores.append(f"{pid}: ordenamiento requiere al menos 3 elementos.")
                # No entregar los elementos ya ordenados ascendentemente.
                nums = [float(e.replace(",", ".")) for e in elems]
                if nums == sorted(nums):
                    errores.append(f"{pid}: los elementos de ordenamiento ya están ordenados.")

    return errores
