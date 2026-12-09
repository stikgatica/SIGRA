FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalamos todas las dependencias de API + RAG para soportar modo real y simulado en contenedor.
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copiamos el paquete, el mapa curricular JSON (1.º-8.º) y el corpus matemático (temas + guías por nivel).
COPY sigra/ /app/sigra/
COPY data/curriculo/ /app/data/curriculo/
COPY data/corpus/ /app/data/corpus/

# Creamos directorios de ejecución y usuario sin privilegios de root.
RUN useradd --create-home --uid 10001 appuser \
    && mkdir -p /app/vectorstore /app/logs \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=15s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/salud', timeout=3)" || exit 1

CMD ["uvicorn", "sigra.api:app", "--host", "0.0.0.0", "--port", "8000"]
