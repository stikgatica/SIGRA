"""Esquemas Pydantic v2 para diagnóstico adaptativo y apoyo RAG en SIGRA 2.0."""

import base64
import binascii
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

PREFIJO_PNG_DATA_URL = "data:image/png;base64,"
FIRMA_MAGICA_PNG = b"\x89PNG\r\n\x1a\n"


def _normalizar_imagen_pizarra(valor: object) -> object:
    """Limpia espacios y normaliza cadenas vacías de una imagen base64 a None."""
    if valor is None:
        return None
    if not isinstance(valor, str):
        raise ValueError("La imagen de la pizarra debe enviarse como texto base64.")
    limpio = valor.strip()
    return limpio if limpio else None


def _validar_png_data_url(valor: str | None) -> str | None:
    """Verifica que la imagen adjunta sea un data URL PNG válido en base64."""
    if valor is None:
        return None
    if not valor.startswith(PREFIJO_PNG_DATA_URL):
        raise ValueError(
            "La imagen de la pizarra debe comenzar con 'data:image/png;base64,'."
        )
    datos_b64 = valor[len(PREFIJO_PNG_DATA_URL) :]
    if not datos_b64:
        raise ValueError("La imagen PNG en base64 no puede estar vacía.")
    try:
        contenido_binario = base64.b64decode(datos_b64, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("La imagen de la pizarra no contiene base64 válido.") from exc
    if not contenido_binario.startswith(FIRMA_MAGICA_PNG):
        raise ValueError("La imagen adjunta no corresponde a un archivo PNG válido.")
    return valor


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
        le=30,
        strict=True,
        description="Límite máximo de preguntas para evitar sesiones extensas o ciclos (2 a 30; por defecto 10, o 16 en modalidad completa).",
    )
    modalidad: Literal["breve", "completa"] | None = Field(
        default=None,
        description="Modalidad opcional: 'breve' (10 preguntas por defecto) o 'completa' (16 preguntas por defecto).",
    )
    bloque: Literal["completo", "sesion_1", "sesion_2"] = Field(
        default="completo",
        description=(
            "Bloque de evaluación por familias SIGRA: 'completo' (todas las familias), "
            "'sesion_1' (Números, Racionales y Álgebra) o 'sesion_2' (Geometría, Medición y Datos)."
        ),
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
        default="",
        max_length=80,
        strict=True,
        description="Respuesta matemática breve entregada por el estudiante.",
    )
    tipo_respuesta: Literal["respuesta", "no_se", "omision"] | None = Field(
        default=None,
        description="Tipo explícito de respuesta: 'respuesta', 'no_se' u 'omision'.",
    )
    desarrollo_escrito: str | None = Field(
        default=None,
        max_length=600,
        description="Pasos o explicación opcional escrita por el estudiante.",
    )

    @field_validator("desarrollo_escrito", mode="before")
    @classmethod
    def normalizar_desarrollo_escrito(cls, valor: object) -> object:
        """Limpia espacios en blanco y normaliza cadenas vacías a None."""
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise ValueError("El desarrollo escrito debe ser una cadena de texto.")
        limpio = valor.strip()
        return limpio if limpio else None

    @model_validator(mode="after")
    def validar_respuesta_segun_tipo(self) -> "RespuestaDiagnosticoEntrada":
        """Exige respuesta no vacía salvo cuando se declara 'no_se' u 'omision'."""
        if self.tipo_respuesta in {"no_se", "omision"}:
            return self
        if not self.respuesta:
            raise ValueError(
                "La respuesta no puede estar vacía cuando tipo_respuesta no es 'no_se' u 'omision'."
            )
        return self


class SesionGrupalItem(BaseModel):
    """Elemento anónimo para construir un informe pedagógico grupal de curso."""

    model_config = ConfigDict(extra="forbid")

    etiqueta_anonima: str | None = Field(
        default=None,
        max_length=60,
        description="Etiqueta anónima del estudiante (ej. 'Estudiante 1'); nunca datos personales.",
    )
    sesion_id: str | None = Field(
        default=None,
        description="Identificador de una sesión ya registrada en memoria.",
    )
    resultado: dict | None = Field(
        default=None,
        description="Resultado diagnóstico completo provisto directamente.",
    )

    @field_validator("etiqueta_anonima", "sesion_id", mode="before")
    @classmethod
    def normalizar_textos_opcionales(cls, valor: object) -> object:
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise ValueError("El campo debe ser una cadena de texto.")
        limpio = valor.strip()
        return limpio if limpio else None

    @model_validator(mode="after")
    def validar_fuente_sesion(self) -> "SesionGrupalItem":
        """Exige `sesion_id` o `resultado` para poder incluir la sesión en el informe grupal."""
        if self.sesion_id is None and self.resultado is None:
            raise ValueError("Cada ítem debe incluir 'sesion_id' o 'resultado'.")
        return self


class InformeGrupalEntrada(BaseModel):
    """Contrato para generar un informe pedagógico grupal anónimo por curso."""

    model_config = ConfigDict(extra="forbid")

    curso: int = Field(
        ...,
        ge=1,
        le=8,
        strict=True,
        description="Curso escolar (1.º a 8.º básico).",
    )
    sesiones: list[SesionGrupalItem] = Field(
        ...,
        min_length=1,
        max_length=60,
        description="Lista de sesiones anónimas del curso (1 a 60).",
    )


class PlanNivelacionGrupalEntrada(BaseModel):
    """Contrato anónimo para solicitar un plan de nivelación grupal con Gemini + RAG."""

    model_config = ConfigDict(extra="forbid")

    curso: int = Field(
        ...,
        ge=1,
        le=8,
        strict=True,
        description="Curso escolar (1.º a 8.º básico).",
    )
    total_estudiantes: int = Field(
        ...,
        ge=1,
        le=60,
        strict=True,
        description="Cantidad total de estudiantes considerados en el diagnóstico grupal (1 a 60).",
    )
    semanas: int = Field(
        default=3,
        ge=1,
        le=12,
        strict=True,
        description="Duración del plan de nivelación en semanas (1 a 12).",
    )
    clases_por_semana: int = Field(
        default=3,
        ge=1,
        le=6,
        strict=True,
        description="Número de clases de Matemática por semana (1 a 6).",
    )
    minutos_por_clase: int = Field(
        default=90,
        ge=30,
        le=180,
        strict=True,
        description="Duración estimada de cada clase en minutos (30 a 180).",
    )
    preguntas_diagnostico: Literal[20, 30] = Field(
        default=20,
        description="Cantidad de preguntas del diagnóstico aplicado al curso (20 o 30).",
    )
    oas_prioritarios: list[str] = Field(
        default_factory=list,
        max_length=6,
        description="Lista de OA prioritarios detectados en el curso (máximo 6).",
    )
    resumen_familias: list[str] = Field(
        default_factory=list,
        max_length=8,
        description="Resumen de resultados por familia curricular SIGRA (máximo 8).",
    )
    errores_frecuentes: list[str] = Field(
        default_factory=list,
        max_length=8,
        description="Errores frecuentes observados en el curso (máximo 8).",
    )
    agrupamientos_resumen: list[str] = Field(
        default_factory=list,
        max_length=8,
        description="Resumen anónimo de agrupamientos pedagógicos sugeridos (máximo 8).",
    )

    @field_validator(
        "oas_prioritarios",
        "resumen_familias",
        "errores_frecuentes",
        "agrupamientos_resumen",
        mode="before",
    )
    @classmethod
    def limpiar_listas_texto(cls, valor: object) -> object:
        """Recorta espacios, descarta textos vacíos y acota cada elemento a 300 caracteres."""
        if valor is None:
            return []
        if not isinstance(valor, list):
            raise ValueError("El campo debe ser una lista de cadenas de texto.")
        limpios: list[str] = []
        for item in valor:
            if not isinstance(item, str):
                raise ValueError("Cada elemento de la lista debe ser una cadena de texto.")
            texto = item.strip()
            if texto:
                limpios.append(texto[:300])
        return limpios


class EvidenciaErrorItem(BaseModel):
    """Evidencia individual de error, omisión o 'No sé' con su pizarra opcional."""

    model_config = ConfigDict(extra="forbid")

    oa: str = Field(
        ...,
        min_length=4,
        max_length=32,
        description="Código oficial del OA evaluado en el ítem con error.",
    )
    variante: str | None = Field(
        default=None,
        max_length=8,
        description="Variante de la pregunta (ej. 'A' o 'B').",
    )
    enunciado: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="Enunciado del ítem donde ocurrió el error o la omisión.",
    )
    respuesta_estudiante: str = Field(
        default="",
        max_length=200,
        description="Respuesta entregada por el estudiante (vacía si omitió).",
    )
    respuesta_esperada: str = Field(
        default="",
        max_length=200,
        description="Respuesta modelo esperada para el ítem.",
    )
    resultado: str = Field(
        ...,
        min_length=2,
        max_length=40,
        description="Resultado clasificado del ítem (ej. 'Error', 'No sé', 'Omisión').",
    )
    imagen_pizarra_base64: str | None = Field(
        default=None,
        max_length=450000,
        description="Imagen PNG opcional de la pizarra asociada a este ítem en data URL base64.",
    )

    @field_validator("oa", "enunciado", "resultado", mode="before")
    @classmethod
    def limpiar_campos_obligatorios(cls, valor: object) -> object:
        if not isinstance(valor, str):
            raise ValueError("El campo debe ser una cadena de texto.")
        return valor.strip()

    @field_validator("variante", mode="before")
    @classmethod
    def normalizar_variante(cls, valor: object) -> object:
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise ValueError("La variante debe ser una cadena de texto.")
        limpio = valor.strip()
        return limpio if limpio else None

    @field_validator("respuesta_estudiante", "respuesta_esperada", mode="before")
    @classmethod
    def normalizar_respuestas(cls, valor: object) -> object:
        if valor is None:
            return ""
        if not isinstance(valor, str):
            raise ValueError("La respuesta debe ser una cadena de texto.")
        return valor.strip()

    @field_validator("imagen_pizarra_base64", mode="before")
    @classmethod
    def normalizar_imagen_pizarra(cls, valor: object) -> object:
        """Limpia espacios y normaliza cadenas vacías de la imagen a None."""
        return _normalizar_imagen_pizarra(valor)

    @field_validator("imagen_pizarra_base64", mode="after")
    @classmethod
    def validar_png_base64(cls, valor: str | None) -> str | None:
        """Verifica que la imagen adjunta sea un data URL PNG válido en base64."""
        return _validar_png_data_url(valor)


class ExplicacionDiagnosticoEntrada(BaseModel):
    """Contrato opcional para solicitar el mini-plan pedagógico con desarrollo y pizarra."""

    model_config = ConfigDict(extra="forbid")

    desarrollo_escrito: str | None = Field(
        default=None,
        max_length=1200,
        description="Desarrollo escrito opcional del estudiante para contextualizar la guía.",
    )
    imagen_pizarra_base64: str | None = Field(
        default=None,
        max_length=450000,
        description="Imagen PNG de la pizarra en formato data URL base64.",
    )
    evidencias_errores: list[EvidenciaErrorItem] = Field(
        default_factory=list,
        max_length=12,
        description="Lista opcional de ítems con error, 'No sé' u omisión (con o sin pizarra).",
    )

    @field_validator("desarrollo_escrito", mode="before")
    @classmethod
    def normalizar_desarrollo_explicacion(cls, valor: object) -> object:
        """Limpia espacios en blanco y normaliza cadenas vacías a None."""
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise ValueError("El desarrollo escrito debe ser una cadena de texto.")
        limpio = valor.strip()
        return limpio if limpio else None

    @field_validator("imagen_pizarra_base64", mode="before")
    @classmethod
    def normalizar_imagen_pizarra(cls, valor: object) -> object:
        """Limpia espacios y normaliza cadenas vacías de la imagen a None."""
        return _normalizar_imagen_pizarra(valor)

    @field_validator("imagen_pizarra_base64", mode="after")
    @classmethod
    def validar_png_base64(cls, valor: str | None) -> str | None:
        """Verifica que la imagen adjunta sea un data URL PNG válido en base64."""
        return _validar_png_data_url(valor)


class ExplicacionLocalEntrada(ExplicacionDiagnosticoEntrada):
    """Contrato anónimo para pedir mini-plan con Gemini + RAG desde un informe .json local.

    Permite analizar archivos traídos desde otros computadores o tras reiniciar el servidor,
    sin requerir sesión activa en memoria y rechazando cualquier dato personal (extra='forbid').
    """

    model_config = ConfigDict(extra="forbid")

    curso: int = Field(
        ...,
        ge=1,
        le=8,
        strict=True,
        description="Curso escolar del estudiante evaluado (1.º a 8.º básico).",
    )
    oa: str = Field(
        ...,
        min_length=4,
        max_length=32,
        description="Código oficial del OA sugerido como punto de partida (ej. 'MA04 OA 18').",
    )
    habilidad: str = Field(
        ...,
        min_length=2,
        max_length=200,
        description="Habilidad matemática asociada al OA sugerido.",
    )
    dificultad_detectada: str | None = Field(
        default=None,
        max_length=400,
        description="Dificultad o error frecuente observado en el informe local.",
    )

    @field_validator("oa", "habilidad", mode="before")
    @classmethod
    def limpiar_campos_obligatorios(cls, valor: object) -> object:
        if not isinstance(valor, str):
            raise ValueError("El campo debe ser una cadena de texto.")
        return valor.strip()

    @field_validator("dificultad_detectada", mode="before")
    @classmethod
    def limpiar_dificultad(cls, valor: object) -> object:
        if valor is None:
            return None
        if not isinstance(valor, str):
            raise ValueError("La dificultad detectada debe ser una cadena de texto.")
        limpio = valor.strip()
        return limpio if limpio else None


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
    formato: Literal["explicacion", "pista", "mini_plan", "plan_grupal"]
    sin_respaldo: bool
    tiene_pizarra: bool = False
    analisis_visual_aplicado: bool = False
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
