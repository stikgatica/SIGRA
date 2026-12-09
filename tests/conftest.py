"""Configuración compartida y cliente HTTP ASGI para las pruebas de SIGRA 2.0."""

import asyncio
import httpx
import pytest

from interfaz.main import app as app_interfaz
from sigra.api import app as app_api


class ClienteASGI:
    """Envoltorio síncrono sobre httpx.AsyncClient + ASGITransport.

    Ejecuta la aplicación FastAPI completa en memoria (rutas, Pydantic, handlers
    y códigos HTTP) sin abrir puertos locales ni hilos en segundo plano.
    """

    def __init__(self, app) -> None:
        self._app = app

    def request(self, metodo: str, ruta: str, **kwargs) -> httpx.Response:
        async def _enviar() -> httpx.Response:
            transporte = httpx.ASGITransport(app=self._app)
            async with httpx.AsyncClient(transport=transporte, base_url="http://test") as cliente:
                return await cliente.request(metodo, ruta, **kwargs)

        return asyncio.run(_enviar())

    def get(self, ruta: str, **kwargs) -> httpx.Response:
        return self.request("GET", ruta, **kwargs)

    def post(self, ruta: str, **kwargs) -> httpx.Response:
        return self.request("POST", ruta, **kwargs)


@pytest.fixture
def cliente_api(monkeypatch):
    """Entrega un cliente para la API en modo simulado por defecto."""
    monkeypatch.setenv("SIGRA_MODO", "simulado")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    return ClienteASGI(app_api)


@pytest.fixture
def cliente_interfaz():
    """Entrega un cliente para el servicio de interfaz web."""
    return ClienteASGI(app_interfaz)
