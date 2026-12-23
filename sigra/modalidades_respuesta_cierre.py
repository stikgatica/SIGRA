"""Cierre curado de modalidades alternativas de respuesta para SIGRA (Fase 2.3).

Cubre las 220 preguntas restantes del banco de 364 tras los primeros 144 ítems:
- 9 preguntas de selección explícita (opciones literales del enunciado).
- 16 preguntas de teclado matemático con símbolos específicos (cuadrículas,
  horarios digitales, ordinales, razones, álgebra y decimales con π).
- 186 preguntas de cálculo numérico con teclado numérico táctil (adecuación de
  acceso motriz sin alterar la habilidad matemática evaluada).
- 9 preguntas documentadas en `PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA` que
  conservan exclusivamente la respuesta escrita original por evaluar evocación
  conceptual abierta sin alternativas en el enunciado.
"""

from __future__ import annotations

import re

from sigra.banco_preguntas import INDICE_PREGUNTAS

PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA: dict[str, str] = {
    "P-MA01-14-A": "Evalúa evocación conceptual abierta de figura 2D (cuadrado) sin opciones en el enunciado; agregar opciones introduciría distractores inventados.",
    "P-MA01-14-B": "Evalúa evocación conceptual abierta de figura 3D (esfera) sin opciones en el enunciado.",
    "P-MA01-17-A": "Evalúa evocación verbal directa del día anterior (martes) sin alternativas explícitas.",
    "P-MA01-17-B": "Evalúa evocación verbal directa del día siguiente (lunes) sin alternativas explícitas.",
    "P-MA02-15-A": "Evalúa reconocimiento conceptual abierto de figura 2D (triángulo) a partir de propiedades.",
    "P-MA02-16-A": "Evalúa reconocimiento conceptual abierto de figura 3D (cono) a partir de propiedades.",
    "P-MA03-15-B": "Evalúa reconocimiento conceptual abierto de figura 3D (pirámide) a partir de su red.",
    "P-MA04-16-A": "Evalúa evocación abierta de la vista 2D superior de un cilindro (círculo).",
    "P-MA04-16-B": "Evalúa evocación abierta de la vista 2D frontal de un cono (triángulo).",
}

MODALIDADES_CIERRE_EXPLICITAS: dict[str, dict] = {
    # =========================================================================
    # A. Selección de representaciones — solo opciones literales del enunciado (9)
    # =========================================================================
    "P-MA01-13-A": {
        "pregunta_id": "P-MA01-13-A",
        "fundamentacion": "Permite seleccionar entre los tres juguetes explícitos del enunciado (auto, pelota u oso).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Auto", "valor": "auto"},
                    {"etiqueta": "Pelota", "valor": "pelota"},
                    {"etiqueta": "Oso", "valor": "oso"},
                ],
            },
        ],
    },
    "P-MA01-13-B": {
        "pregunta_id": "P-MA01-13-B",
        "fundamentacion": "Permite seleccionar entre los tres objetos explícitos del estante (libros, lápices o mochilas).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Libros", "valor": "libros"},
                    {"etiqueta": "Lápices", "valor": "lápices"},
                    {"etiqueta": "Mochilas", "valor": "mochilas"},
                ],
            },
        ],
    },
    "P-MA01-18-A": {
        "pregunta_id": "P-MA01-18-A",
        "fundamentacion": "Permite seleccionar entre los tres lápices explícitos del enunciado (rojo, azul o verde).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Rojo", "valor": "rojo"},
                    {"etiqueta": "Azul", "valor": "azul"},
                    {"etiqueta": "Verde", "valor": "verde"},
                ],
            },
        ],
    },
    "P-MA01-20-B": {
        "pregunta_id": "P-MA01-20-B",
        "fundamentacion": "Permite seleccionar entre los tres deportes explícitos del pictograma (Fútbol, Natación o Tenis).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Fútbol", "valor": "Fútbol"},
                    {"etiqueta": "Natación", "valor": "Natación"},
                    {"etiqueta": "Tenis", "valor": "Tenis"},
                ],
            },
        ],
    },
    "P-MA02-14-A": {
        "pregunta_id": "P-MA02-14-A",
        "fundamentacion": "Permite seleccionar entre los tres colores de casa explícitos del enunciado (roja, azul o verde).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Roja", "valor": "roja"},
                    {"etiqueta": "Azul", "valor": "azul"},
                    {"etiqueta": "Verde", "valor": "verde"},
                ],
            },
        ],
    },
    "P-MA02-14-B": {
        "pregunta_id": "P-MA02-14-B",
        "fundamentacion": "Permite seleccionar entre los cuatro objetos explícitos de la repisa.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Taza", "valor": "taza"},
                    {"etiqueta": "Plato", "valor": "plato"},
                    {"etiqueta": "Vaso", "valor": "vaso"},
                    {"etiqueta": "Cuchara", "valor": "cuchara"},
                ],
            },
        ],
    },
    "P-MA04-19-B": {
        "pregunta_id": "P-MA04-19-B",
        "fundamentacion": "Permite seleccionar entre los tres ángulos explícitos del enunciado (A, B o C).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Ángulo A", "valor": "A"},
                    {"etiqueta": "Ángulo B", "valor": "B"},
                    {"etiqueta": "Ángulo C", "valor": "C"},
                ],
            },
        ],
    },
    "P-MA05-11-B": {
        "pregunta_id": "P-MA05-11-B",
        "fundamentacion": "Permite seleccionar entre las tres personas explícitas de la carrera (Ana, Bruno o Carla).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Ana", "valor": "Ana"},
                    {"etiqueta": "Bruno", "valor": "Bruno"},
                    {"etiqueta": "Carla", "valor": "Carla"},
                ],
            },
        ],
    },
    "P-MA05-25-A": {
        "pregunta_id": "P-MA05-25-A",
        "fundamentacion": "Permite seleccionar entre los tres colores explícitos de la ruleta (verde, amarillo o rojo).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Verde", "valor": "verde"},
                    {"etiqueta": "Amarillo", "valor": "amarillo"},
                    {"etiqueta": "Rojo", "valor": "rojo"},
                ],
            },
        ],
    },
    # =========================================================================
    # B. Teclado matemático con símbolos específicos (16)
    # =========================================================================
    "P-MA01-02-A": {
        "pregunta_id": "P-MA01-02-A",
        "fundamentacion": "Teclado numérico con símbolo ordinal 'º' para indicar posición en la fila.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["º"]}],
    },
    "P-MA01-02-B": {
        "pregunta_id": "P-MA01-02-B",
        "fundamentacion": "Teclado numérico con símbolo ordinal 'º' para indicar lugar de llegada.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["º"]}],
    },
    "P-MA02-18-A": {
        "pregunta_id": "P-MA02-18-A",
        "fundamentacion": "Teclado numérico con ':' para escribir horas en formato digital.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":"]}],
    },
    "P-MA02-18-B": {
        "pregunta_id": "P-MA02-18-B",
        "fundamentacion": "Teclado numérico con ':' para escribir horas en formato digital.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":"]}],
    },
    "P-MA03-14-A": {
        "pregunta_id": "P-MA03-14-A",
        "fundamentacion": "Teclado con letras de columna A–D y dígitos para coordenadas de cuadrícula.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["A", "B", "C", "D"]}],
    },
    "P-MA03-14-B": {
        "pregunta_id": "P-MA03-14-B",
        "fundamentacion": "Teclado con letras de columna A–D y dígitos para coordenadas de cuadrícula.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["A", "B", "C", "D"]}],
    },
    "P-MA03-20-A": {
        "pregunta_id": "P-MA03-20-A",
        "fundamentacion": "Teclado numérico con ':' para lectura de reloj digital.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":"]}],
    },
    "P-MA03-20-B": {
        "pregunta_id": "P-MA03-20-B",
        "fundamentacion": "Teclado numérico con ':' para escribir hora en formato digital.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":"]}],
    },
    "P-MA04-15-A": {
        "pregunta_id": "P-MA04-15-A",
        "fundamentacion": "Teclado con letras de columna A–E y dígitos para coordenada absoluta.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["A", "B", "C", "D", "E"]}],
    },
    "P-MA04-20-A": {
        "pregunta_id": "P-MA04-20-A",
        "fundamentacion": "Teclado numérico con ':' para hora en formato 24 horas.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":"]}],
    },
    "P-MA04-20-B": {
        "pregunta_id": "P-MA04-20-B",
        "fundamentacion": "Teclado numérico con ':', espacio, A.M. y P.M. para formato de 12 horas.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":", " ", "A.M.", "P.M."]}],
    },
    "P-MA06-03-A": {
        "pregunta_id": "P-MA06-03-A",
        "fundamentacion": "Teclado numérico con ':' y '/' para escribir razones simplificadas.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":", "/"]}],
    },
    "P-MA06-03-B": {
        "pregunta_id": "P-MA06-03-B",
        "fundamentacion": "Teclado numérico con ':' y '/' para simplificar razones.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [":", "/"]}],
    },
    "P-MA07-07-B": {
        "pregunta_id": "P-MA07-07-B",
        "fundamentacion": "Teclado algebraico con a, b, + y - para reducción de términos semejantes.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["a", "b", " ", "+", "-"]}],
    },
    "P-MA07-11-A": {
        "pregunta_id": "P-MA07-11-A",
        "fundamentacion": "Teclado matemático con coma decimal para perímetro del círculo con π ≈ 3,14.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA07-11-B": {
        "pregunta_id": "P-MA07-11-B",
        "fundamentacion": "Teclado matemático con coma decimal para área del círculo con π ≈ 3,14.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
}


def construir_modalidades_cierre(ya_asignadas: set[str]) -> dict[str, dict]:
    """Combina las 25 definiciones explícitas y genera teclado numérico táctil
    para las 186 preguntas numéricas restantes, excluyendo las 9 conceptuales abiertas.
    """
    resultado: dict[str, dict] = dict(MODALIDADES_CIERRE_EXPLICITAS)
    ocupadas = ya_asignadas | set(resultado.keys()) | set(PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA.keys())

    for pid, preg in INDICE_PREGUNTAS.items():
        if pid in ocupadas:
            continue
        rm = preg["respuesta_modelo"].strip()
        teclas_extra: list[str] = []
        if "°" in rm or "º" in rm:
            teclas_extra = ["°"]
        elif "," in rm and re.search(r"\d,\d", rm):
            teclas_extra = [","]

        resultado[pid] = {
            "pregunta_id": pid,
            "fundamentacion": (
                "Teclado numérico táctil como adecuación de acceso motriz; "
                "conserva íntegramente el cálculo y la habilidad matemática evaluada."
            ),
            "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": teclas_extra}],
        }

    return resultado
