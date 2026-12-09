"""Trazabilidad estructurada en JSONL sin almacenar preguntas ni secretos."""

import contextvars
import json
import logging
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

# Identificador único de cada consulta para correlacionar eventos sin datos personales.
trace_id_var: contextvars.ContextVar[str] = contextvars.ContextVar(
    "trace_id_sigra", default="sin-traza"
)

# Claves bloqueadas para garantizar que nunca se guarden mensajes completos ni secretos.
CLAVES_PROHIBIDAS = {
    "pregunta",
    "respuesta",
    "texto",
    "prompt",
    "api_key",
    "gemini_api_key",
    "google_api_key",
    "token",
    "secret",
    "password",
}


class FormateadorJSONL(logging.Formatter):
    """Convierte cada registro de log en una línea JSON limpia y auditable."""

    def format(self, record: logging.LogRecord) -> str:
        evento = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "nivel": record.levelname,
            "trace_id": trace_id_var.get(),
            "evento": record.getMessage(),
        }
        datos = getattr(record, "datos_evento", None)
        if isinstance(datos, dict):
            for clave, valor in datos.items():
                if clave.lower() not in CLAVES_PROHIBIDAS:
                    evento[clave] = valor
        return json.dumps(evento, ensure_ascii=False)


_logger_inicializado = False


def obtener_logger(ruta_archivo: str | Path | None = None) -> logging.Logger:
    """Devuelve el logger único de SIGRA, configurándolo una sola vez."""
    global _logger_inicializado
    logger = logging.getLogger("sigra.trazas")
    if _logger_inicializado and ruta_archivo is None:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Si se pide una ruta explícita (por ejemplo en pruebas), reiniciamos los handlers.
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)

    formateador = FormateadorJSONL()
    consola = logging.StreamHandler(sys.stdout)
    consola.setFormatter(formateador)
    logger.addHandler(consola)

    ruta_final = ruta_archivo or os.getenv("SIGRA_LOG_PATH")
    if ruta_final:
        destino = Path(ruta_final)
        destino.parent.mkdir(parents=True, exist_ok=True)
        archivo = logging.FileHandler(destino, encoding="utf-8")
        archivo.setFormatter(formateador)
        logger.addHandler(archivo)

    _logger_inicializado = True
    return logger


def nuevo_trace_id() -> str:
    """Genera un identificador corto de 12 caracteres y lo activa en el contexto."""
    identificador = uuid.uuid4().hex[:12]
    trace_id_var.set(identificador)
    return identificador


def registrar_evento(evento: str, **datos) -> None:
    """Registra métricas operativas filtrando cualquier campo sensible."""
    logger = obtener_logger()
    seguros = {k: v for k, v in datos.items() if k.lower() not in CLAVES_PROHIBIDAS}
    logger.info(evento, extra={"datos_evento": seguros})
