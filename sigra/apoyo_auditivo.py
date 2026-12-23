"""Módulo independiente de apoyos auditivos inclusivos y verbalización matemática.

Transforma deterministamente los enunciados del banco original de SIGRA a texto
natural en español para lectura mediante Web Speech API en el navegador, sin
modificar los enunciados escritos, sin servicios externos y sin revelar respuestas.
"""

from __future__ import annotations

from copy import deepcopy
import re

from sigra.banco_preguntas import INDICE_PREGUNTAS

# Preguntas donde la lectura en voz alta compromete la validez diagnóstica
# porque pronunciar el número en español verbaliza literalmente la respuesta
# (valor posicional o descomposición aditiva).
PREGUNTAS_SIN_APOYO_AUDITIVO: dict[str, dict] = {
    "P-MA02-05-A": {
        "pregunta_id": "P-MA02-05-A",
        "habilitado": False,
        "motivo_restriccion": (
            "Al leer en voz alta '73' ('setenta y tres'), el audio verbaliza "
            "directamente la descomposición aditiva 'setenta' (70), alterando la habilidad evaluada."
        ),
    },
    "P-MA02-07-A": {
        "pregunta_id": "P-MA02-07-A",
        "habilitado": False,
        "motivo_restriccion": (
            "Al leer en voz alta el número '84' ('ochenta y cuatro'), el audio "
            "pronuncia directamente el valor posicional 'ochenta' (80)."
        ),
    },
    "P-MA03-05-A": {
        "pregunta_id": "P-MA03-05-A",
        "habilitado": False,
        "motivo_restriccion": (
            "Al leer en voz alta el puntaje '742' ('setecientos cuarenta y dos'), "
            "el audio pronuncia directamente el valor posicional 'setecientos' (700)."
        ),
    },
    "P-MA04-01-B": {
        "pregunta_id": "P-MA04-01-B",
        "habilitado": False,
        "motivo_restriccion": (
            "Al leer en voz alta '8 365' ('ocho mil trescientos sesenta y cinco'), "
            "el audio pronuncia directamente el valor posicional 'ocho mil' (8 000)."
        ),
    },
    "P-MA05-01-A": {
        "pregunta_id": "P-MA05-01-A",
        "habilitado": False,
        "motivo_restriccion": (
            "Al leer en voz alta '4 720 500' ('cuatro millones setecientos veinte mil "
            "quinientos'), el audio verbaliza el orden de magnitud del dígito 7 (700 000)."
        ),
    },
}

_DENOMINADORES_SINGULAR: dict[int, str] = {
    2: "medio",
    3: "tercio",
    4: "cuarto",
    5: "quinto",
    6: "sexto",
    7: "séptimo",
    8: "octavo",
    9: "noveno",
    10: "décimo",
    12: "doceavo",
    15: "quinceavo",
}

_DENOMINADORES_PLURAL: dict[int, str] = {
    2: "medios",
    3: "tercios",
    4: "cuartos",
    5: "quintos",
    6: "sextos",
    7: "séptimos",
    8: "octavos",
    9: "novenos",
    10: "décimos",
    12: "doceavos",
    15: "quinceavos",
}

_ORDINALES_LECTURA: dict[str, str] = {
    "1": "primero",
    "2": "segundo",
    "3": "tercero",
    "4": "cuarto",
    "5": "quinto",
    "6": "sexto",
    "7": "séptimo",
    "8": "octavo",
}


def _verbalizar_fraccion_numerica(num_str: str, den_str: str) -> str:
    """Convierte una fracción numérica a lectura natural en español (ej: 3/4 -> '3 cuartos')."""
    negativo = num_str.startswith("-")
    num = abs(int(num_str))
    den = int(den_str)
    prefijo = "menos " if negativo else ""
    if num == 1 and den in _DENOMINADORES_SINGULAR:
        return f"{prefijo}un {_DENOMINADORES_SINGULAR[den]}"
    if den in _DENOMINADORES_PLURAL:
        return f"{prefijo}{num} {_DENOMINADORES_PLURAL[den]}"
    return f"{prefijo}{num} sobre {den}"


def _limpiar_marcado_tecnico(texto: str) -> str:
    """Elimina etiquetas HTML y comandos básicos LaTeX/KaTeX para que nunca se lean códigos."""
    t = re.sub(r"<[^>]+>", " ", texto)
    # Comandos LaTeX frecuentes en caso de aparecer.
    t = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", t)
    t = re.sub(r"\\sqrt\{([^}]+)\}", r"√\1", t)
    t = t.replace(r"\times", "×").replace(r"\div", "÷").replace(r"\pi", "π")
    t = re.sub(r"\\(?:left|right|text|mathrm|mathbf)\b", " ", t)
    t = re.sub(r"\\[\(\)\[\]]", " ", t)
    # Solo eliminar delimitadores LaTeX $$...$$ (sin tocar el signo peso chileno $500).
    t = re.sub(r"\$\$([^$]+)\$\$", r"\1", t)
    return t


def verbalizar_enunciado_matematico(enunciado: str) -> dict:
    """Convierte un enunciado matemático de SIGRA en texto natural para Web Speech API.

    Devuelve un dict con:
    - `ok`: bool indicando si la verbalización determinista es segura y limpia.
    - `texto_verbalizado`: cadena lista para lectura auditiva (o vacía si `ok=False`).
    - `advertencia`: mensaje opcional si quedaron símbolos técnicos sin interpretar.
    """
    if not enunciado or not enunciado.strip():
        return {
            "ok": False,
            "texto_verbalizado": "",
            "advertencia": "Enunciado vacío.",
        }

    t = _limpiar_marcado_tecnico(enunciado)

    # 1. Limpieza de palotes crudos cuando el texto ya indica el conteo entre paréntesis.
    t = re.sub(r"\|{2,}\s*", "", t)

    # 2. Clave de diagrama de tallo y hojas: "2 | 3 = 23" -> "tallo 2, hoja 3 es igual a 23".
    t = re.sub(r"(\d+)\s*\|\s*(\d+)", r"tallo \1, hoja \2", t)

    # 3. Moneda chilena ($500, $20 000, $1 200): quitar separador de miles para lectura fluida.
    def _reemplazar_pesos(m: re.Match) -> str:
        cifra = re.sub(r"\s+", "", m.group(1))
        return f"{cifra} pesos"

    t = re.sub(r"\$\s*(\d{1,3}(?:\s\d{3})+|\d+)", _reemplazar_pesos, t)
    # Símbolo ($) suelto en encabezados o indicaciones.
    t = re.sub(r"\(\$\)", "(en pesos)", t)

    # 4. Unir separadores de miles con espacio en números grandes (ej: "18 000" -> "18000").
    t = re.sub(r"\b(\d{1,3}(?:\s\d{3})+)\b", lambda m: re.sub(r"\s+", "", m.group(1)), t)

    # 5. Horarios (A.M./P.M. y formato 24 h como 19:15, 6:00, 3:30).
    def _reemplazar_hora_ampm(m: re.Match) -> str:
        hora, mins, periodo = m.group(1), m.group(2), m.group(3).upper()
        tramo = "de la mañana" if periodo.startswith("A") else "de la tarde"
        if mins == "00":
            return f"{hora} {tramo}"
        return f"{hora} con {mins} {tramo}"

    t = re.sub(r"\b(\d{1,2}):(\d{2})\s*(A\.M\.|P\.M\.)", _reemplazar_hora_ampm, t, flags=re.IGNORECASE)

    def _reemplazar_hora_24(m: re.Match) -> str:
        hora, mins = m.group(1), m.group(2)
        if mins == "00":
            return f"{hora} en punto"
        return f"{hora} horas con {mins} minutos"

    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", _reemplazar_hora_24, t)

    # 6. Razones numéricas (ej: 2:5, 6:9) tras haber convertido horarios.
    t = re.sub(r"\b(\d+)\s*:\s*(\d+)\b", r"\1 es a \2", t)

    # 7. Potencias y raíces (², ³, ⁰, ^, √).
    t = re.sub(r"√\s*(\d+)", r"raíz cuadrada de \1", t)
    t = re.sub(r"(\d+|[a-zA-Z])\s*²", r"\1 al cuadrado", t)
    t = re.sub(r"(\d+|[a-zA-Z])\s*³", r"\1 al cubo", t)
    t = re.sub(r"(\d+|[a-zA-Z])\s*⁰", r"\1 elevado a 0", t)
    t = re.sub(r"\(([^)]+)\)³", r"paréntesis \1 cierro paréntesis al cubo", t)
    t = re.sub(r"\(([^)]+)\)²", r"paréntesis \1 cierro paréntesis al cuadrado", t)
    t = re.sub(r"([a-zA-Z0-9]+)\^([a-zA-Z0-9\-]+)", r"\1 elevado a \2", t)

    # 8. Unidades compuestas y simples (antes de procesar fracciones/letras sueltas).
    t = re.sub(r"\bcm²\b", "centímetros cuadrados", t)
    t = re.sub(r"\bcm³\b", "centímetros cúbicos", t)
    t = re.sub(r"\bm²\b", "metros cuadrados", t)
    t = re.sub(r"\bm³\b", "metros cúbicos", t)
    t = re.sub(r"°\s*C\b", " grados Celsius", t)
    t = re.sub(r"(\d+)\s*°", r"\1 grados", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*km\b", r"\1 kilómetros", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*cm\b", r"\1 centímetros", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*mm\b", r"\1 milímetros", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*kg\b", r"\1 kilogramos", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*g\b", r"\1 gramos", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*m\b", r"\1 metros", t)
    t = re.sub(r"\b(\d+(?:,\d+)?)\s*s\b", r"\1 segundos", t)
    t = re.sub(r"\(cm\)", "(centímetros)", t)
    t = re.sub(r"\(m\)", "(metros)", t)
    t = re.sub(r"\(mm\)", "(milímetros)", t)
    t = re.sub(r"\(kg\)", "(kilogramos)", t)
    t = re.sub(r"\(g\)", "(gramos)", t)

    # 9. Números mixtos y fracciones (ej: "1 2/3", "3/4", "-2/3", "x/4", "a/b").
    def _reemplazar_mixto(m: re.Match) -> str:
        entero = int(m.group(1))
        palabra_entero = "entero" if entero == 1 else "enteros"
        frac = _verbalizar_fraccion_numerica(m.group(2), m.group(3))
        return f"{entero} {palabra_entero} y {frac}"

    t = re.sub(r"\b(\d+)\s+(\d+)/(\d+)\b", _reemplazar_mixto, t)
    t = re.sub(
        r"(?<![a-zA-Z0-9])(-?\d+)/(\d+)(?![a-zA-Z0-9])",
        lambda m: _verbalizar_fraccion_numerica(m.group(1), m.group(2)),
        t,
    )
    t = re.sub(r"\bx/(\d+)\b", r"equis dividido por \1", t)
    t = re.sub(r"\b-a/b\b", "menos a sobre be", t)
    t = re.sub(r"\ba/b\b", "a sobre be", t)

    # 10. Porcentajes y decimales.
    t = re.sub(r"(\d+(?:,\d+)?)\s*%", r"\1 por ciento", t)
    t = re.sub(r"(\d+),(\d+)", r"\1 coma \2", t)

    # 11. Pares ordenados y coordenadas: "(-2, 3)" -> "par ordenado menos 2 coma 3".
    t = re.sub(r"\(\s*x\s*,\s*y\s*\)", "par ordenado equis coma i griega", t)
    t = re.sub(r"\(\s*a\s*,\s*b\s*\)", "par ordenado a coma be", t)
    t = re.sub(
        r"\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)",
        r"par ordenado \1 coma \2",
        t,
    )

    # 12. Funciones y expresiones algebraicas.
    t = re.sub(r"\bf\(x\)", "efe de equis", t)
    t = re.sub(r"\bf\((-?\d+)\)", r"efe de \1", t)
    t = re.sub(r"(\d+)\s*\(([^)]+)\)", r"\1 por paréntesis \2 cierro paréntesis", t)
    t = re.sub(r"\b(\d+(?:\scoma\s\d+)?)x\b", r"\1 equis", t)
    t = re.sub(r"\b(\d+)y\b", r"\1 i griega", t)
    t = re.sub(r"\b(\d+)n\b", r"\1 ene", t)
    t = re.sub(r"\b(\d+)a\b", r"\1 a", t)
    t = re.sub(r"\b(\d+)b\b", r"\1 be", t)
    t = re.sub(r"\bx\b", "equis", t)

    # 13. Símbolos matemáticos, operaciones, flechas, incógnitas y ordinales.
    t = t.replace("π", " pi ")
    t = t.replace("≈", " es aproximadamente ")
    t = t.replace("×", " por ")
    t = t.replace("÷", " dividido por ")
    t = t.replace("→", " corresponde a ")
    t = t.replace("△", " triángulo ")
    t = t.replace("□", " cuadrado ")
    t = re.sub(r"_{2,}", " espacio en blanco ", t)
    t = re.sub(r"\b([1-8])\.?º\b", lambda m: _ORDINALES_LECTURA.get(m.group(1), m.group(0)), t)

    # Operadores binarios y signos negativos.
    t = t.replace("−", " menos ")
    t = re.sub(r"\s+\+\s+", " más ", t)
    t = re.sub(r"\(\s*\+(\d+)", r"(más \1", t)
    t = re.sub(r"\s+-\s+", " menos ", t)
    t = re.sub(r"(^|[\s\(])-(\d+)", r"\1menos \2", t)
    t = re.sub(r"\s*=\s*", " es igual a ", t)
    t = re.sub(r"\s*<\s*", " es menor que ", t)
    t = re.sub(r"\s*>\s*", " es mayor que ", t)

    # Limpieza de espacios redundantes y puntuación suelta.
    t = re.sub(r"\s+([,.;:?])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t).strip()

    # Verificación de seguridad: no deben quedar símbolos técnicos sin verbalizar.
    restantes = re.findall(r"[<>=×÷√²³⁰\^\|△□\\]", t)
    if restantes:
        return {
            "ok": False,
            "texto_verbalizado": "",
            "advertencia": f"Quedaron símbolos sin verbalizar: {sorted(set(restantes))}",
        }

    return {
        "ok": True,
        "texto_verbalizado": t,
        "advertencia": None,
    }


def obtener_apoyo_auditivo_pregunta(pregunta_id: str) -> dict:
    """Devuelve la configuración auditiva determinista para una pregunta real de SIGRA.

    Nunca incluye la respuesta esperada, pistas ni retroalimentación.
    """
    pid = (pregunta_id or "").strip()
    pregunta = INDICE_PREGUNTAS.get(pid)
    if pregunta is None:
        return {
            "pregunta_id": pid,
            "disponible": False,
            "habilitado": False,
            "texto_verbalizado": "",
            "motivo_restriccion": "Pregunta no encontrada en el banco.",
        }

    restriccion = PREGUNTAS_SIN_APOYO_AUDITIVO.get(pid)
    if restriccion is not None:
        return {
            "pregunta_id": pid,
            "disponible": True,
            "habilitado": False,
            "texto_verbalizado": "",
            "motivo_restriccion": restriccion["motivo_restriccion"],
        }

    resultado = verbalizar_enunciado_matematico(pregunta["enunciado"])
    if not resultado["ok"]:
        return {
            "pregunta_id": pid,
            "disponible": True,
            "habilitado": False,
            "texto_verbalizado": "",
            "motivo_restriccion": (
                "Verbalización en revisión docente: "
                + str(resultado.get("advertencia") or "expresión no verbalizable con seguridad.")
            ),
        }

    return {
        "pregunta_id": pid,
        "disponible": True,
        "habilitado": True,
        "texto_verbalizado": resultado["texto_verbalizado"],
        "motivo_restriccion": None,
    }


def listar_restricciones_auditivas() -> dict[str, dict]:
    """Devuelve copia del registro de preguntas con apoyo auditivo deshabilitado."""
    return deepcopy(PREGUNTAS_SIN_APOYO_AUDITIVO)
