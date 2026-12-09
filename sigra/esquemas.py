"""Esquemas Pydantic v2 para diagnóstico adaptativo y apoyo RAG en SIGRA 2.0."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class InicioDiagnosticoEntrada(BaseModel):
    """Contrato para iniciar una evaluación diagnóstica adaptativa por curso."""

    model_config = ConfigDict(extra="forbid")

    curso: int = Field(
        ...,
        ge=1,
        le=8,
        strict=True,
        description="Curso que inicia el año escolar (1.º a 8.º básico).",
    )
    max_preguntas: int | None = Field(
        default=None,
        ge=2,
        le=24,
        strict=True,
        description="Límite máximo de preguntas para evitar sesiones extensas o ciclos (por defecto 10, o 16 en modalidad completa).",
    )
    modalidad: Literal["breve", "completa"] | None = Field(
        default=None,
        description="Modalidad opcional: 'breve' (10 preguntas por defecto) o 'completa' (16 preguntas por defecto).",
    )
    max_descensos_por_rama: int | None = Field(
        default=None,
        ge=1,
        le=5,
        strict=True,
        description="Límite opcional de descensos consecutivos por rama de entrada (1 a 5).",
    )

    @model_validator(mode="after")
    def resolver_max_preguntas(self) -> "InicioDiagnosticoEntrada":
        """Asigna el presupuesto por defecto según modalidad cuando no se envía `max_preguntas`."""
        if self.max_preguntas is None:
            self.max_preguntas = 16 if self.modalidad == "completa" else 10
        return self


class RespuestaDiagnosticoEntrada(BaseModel):
    """Contrato para enviar la respuesta del estudiante a la pregunta activa."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    respuesta: str = Field(
        ...,
        min_length=1,
        max_length=80,
        strict=True,
        description="Respuesta matemática breve entregada por el estudiante.",
    )


class ConsultaEntrada(BaseModel):
    """Contrato auxiliar para explicaciones pedagógicas posteriores con RAG."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    pregunta: str = Field(
        ...,
        min_length=3,
        max_length=500,
        strict=True,
        description="Consulta pedagógica de apoyo (3 a 500 caracteres).",
    )
    curso: int = Field(
        ...,
        ge=1,
        le=8,
        strict=True,
        description="Nivel escolar de 1.º a 8.º básico.",
    )
    k: int = Field(
        default=3,
        ge=1,
        le=5,
        strict=True,
        description="Cantidad máxima de fragmentos a recuperar del corpus (1 a 5).",
    )
    formato: Literal["explicacion", "pista"] = Field(
        default="explicacion",
        description="Tipo de guía pedagógica solicitada: explicacion o pista.",
    )


class RespuestaConsulta(BaseModel):
    """Respuesta estructurada del apoyo pedagógico RAG con fuentes."""

    respuesta: str
    fuentes: list[str]
    curso: int
    nivel_explicacion: str
    modo: Literal["real", "simulado"]
    formato: Literal["explicacion", "pista"]
    sin_respaldo: bool
    trace_id: str
    latencia_ms: int
    uso: dict | None = None


class ErrorRespuesta(BaseModel):
    """Formato uniforme de error para evitar exponer trazas internas."""

    codigo: str
    mensaje: str


class SaludRespuesta(BaseModel):
    """Estado operativo del servicio API de SIGRA 2.0."""

    estado: str
    servicio: str
    modo_rag: str
    cursos_habilitados: list[int]
    total_oas: int
    total_familias_sigra: int = 6
    total_preguntas: int
    corpus_documentos: int
    indice_disponible: bool
    clave_gemini_configurada: bool


class TemaDisponible(BaseModel):
    """Resumen de un tema matemático incluido en el corpus de apoyo."""

    archivo: str
    titulo: str
    cursos_sugeridos: str
