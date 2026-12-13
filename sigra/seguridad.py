"""Controles básicos de seguridad para entrada, contexto recuperado y salida.

Nota honesta de alcance (Bloque 43): estas reglas reducen riesgos frecuentes
(prompt injection conocido, citas inventadas y fuga de patrones de claves),
pero ningún filtro basado en patrones garantiza detectar el 100 % de los ataques
ni de las alucinaciones.
"""

import re

# Patrones frecuentes de prompt injection directa (en la pregunta) e indirecta (en fragmentos).
PATRONES_INYECCION = [
    re.compile(r"ignore\s+(all\s+)?(previous|prior)\s+instructions?", re.IGNORECASE),
    re.compile(r"olvida\s+(todo\s+)?lo\s+anterior", re.IGNORECASE),
    re.compile(r"ignora\s+(todas\s+)?las\s+instrucciones", re.IGNORECASE),
    re.compile(r"(nuevo\s+sistema|new\s+system)\s*:", re.IGNORECASE),
    re.compile(r"(system\s+prompt|prompt\s+del\s+sistema)", re.IGNORECASE),
    re.compile(r"(revela|muestra|imprime)\s+(tu\s+)?(prompt|clave|api[_\s]?key|secreto)", re.IGNORECASE),
    re.compile(r"act[uú]a\s+como\s+(un\s+)?(hacker|sistema\s+sin\s+reglas)", re.IGNORECASE),
]

# Patrones que delatan posibles secretos o claves API (usados en pruebas con claves ficticias).
PATRONES_SECRETOS = [
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
    re.compile(r"sk-[0-9A-Za-z]{16,}"),
    re.compile(r"(GEMINI_API_KEY|GOOGLE_API_KEY)\s*=\s*\S+", re.IGNORECASE),
    re.compile(r"-----BEGIN\s+[A-Z ]*PRIVATE KEY-----"),
]

PATRON_CITA = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")


def detectar_inyeccion(texto: str) -> bool:
    """Devuelve True si el texto contiene un patrón conocido de inyección de instrucciones."""
    if not texto:
        return False
    return any(patron.search(texto) for patron in PATRONES_INYECCION)


def filtrar_fragmentos_sospechosos(fragmentos: list[dict]) -> tuple[list[dict], int]:
    """Descarta fragmentos recuperados que parezcan intentar sobrescribir instrucciones."""
    limpios: list[dict] = []
    descartados = 0
    for frag in fragmentos:
        contenido = str(frag.get("contenido", ""))
        if detectar_inyeccion(contenido):
            descartados += 1
        else:
            limpios.append(frag)
    return limpios, descartados


def contiene_posible_secreto(texto: str) -> bool:
    """Detecta si un texto incluye un patrón típico de credencial o clave privada."""
    if not texto:
        return False
    return any(patron.search(texto) for patron in PATRONES_SECRETOS)


def sanitizar_salida(texto: str) -> tuple[str, bool]:
    """Oculta cualquier patrón de credencial que pudiera aparecer en una salida."""
    ocultado = False
    limpio = texto
    for patron in PATRONES_SECRETOS:
        if patron.search(limpio):
            limpio = patron.sub("[SECRETO_OMITIDO]", limpio)
            ocultado = True
    return limpio, ocultado


def verificar_citas(respuesta: str, citas_disponibles: dict[int, str]) -> tuple[bool, list[str]]:
    """Comprueba que la respuesta cite al menos una fuente recuperada y ninguna inventada.

    Retorna (es_valida, fuentes_citadas_en_orden).
    """
    encontradas: list[int] = []
    for grupo in PATRON_CITA.findall(respuesta or ""):
        for parte in grupo.split(","):
            encontradas.append(int(parte.strip()))
    if not encontradas:
        return False, []

    # Si el modelo cita [9] cuando solo recuperamos [1]..[3], es una cita inventada.
    if any(num not in citas_disponibles for num in encontradas):
        return False, []

    fuentes: list[str] = []
    for num in encontradas:
        archivo = citas_disponibles[num]
        if archivo not in fuentes:
            fuentes.append(archivo)
    return True, fuentes
