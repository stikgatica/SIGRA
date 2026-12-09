"""Motor determinista de diagnóstico y reforzamiento adaptativo (1.º a 8.º básico).

Implementa el ciclo pedagógico de SIGRA 2.0 sobre el Mapa de Progresión Curricular SIGRA:
- Mantiene el `curso_evaluado` del estudiante SEPARADO del `nivel_contenido_actual`
  del OA que está reforzando temporalmente.
- Ante un error aislado (1 intento) en un OA de entrada: clasifica el distractor o
  error típico, entrega pista orientadora y presenta una variante equivalente del mismo
  OA sin bajar de nivel.
- Ante dificultad persistente (0/2) en un OA de entrada: guarda el OA original en
  `pila_retorno` y retrocede hacia el OA previo prioritario (distractor/error ->
  principal -> alternativos -> BFS).
- Descenso ágil en prerrequisitos: cuando el estudiante ya descendió a un OA
  prerrequisito y falla su primera pregunta (variante A), si existen prerrequisitos
  evaluables y no se supera `max_descensos_por_rama`, cierra ese escalón como
  `requiere_apoyo` y baja de inmediato al siguiente nivel inferior; si acierta la
  variante A, siempre pide la variante B para confirmar dominio (2/2).
- Si el estudiante domina el prerrequisito (2/2): retorna al OA objetivo para verificar
  la recuperación. Si vuelve a fallar al retornar, explora un OA no visitado de
  `oa_retroceso_alternativos` antes de cerrar como `requiere_apoyo`.
- Si el OA es fundacional (`oa_retroceso_principal is None`): registra
  `habilidades_fundamentales_ingreso` como base de apoyo pedagógico.
- Previene ciclos infinitos (`oas_cerrados`, `retornos_por_oa`, `max_preguntas`) y
  no repite preguntas (`preguntas_usadas`).
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field

from sigra.banco_preguntas import (
    BANCO_PREGUNTAS,
    obtener_pregunta_retorno_oa,
    obtener_siguiente_pregunta_para_oa,
    verificar_respuesta,
)
from sigra.diagnostico_cognitivo import (
    clasificar_tipo_respuesta,
    evaluar_diagnostico_cognitivo,
)
from sigra.informes import construir_informe_individual
from sigra.mapa_curricular import (
    MAPA_CURRICULAR,
    buscar_prerrequisitos_evaluables,
    obtener_ejercicios_reforzamiento,
    obtener_familia_principal,
    obtener_familias_aprendizaje,
    obtener_habilidades_fundamentales_ingreso,
    obtener_habilidades_transversales,
    obtener_nombre_familia,
    obtener_oa,
    obtener_oas_de_entrada,
    obtener_retroceso_principal,
    obtener_retrocesos_alternativos,
    obtener_ruta_retroceso_por_error,
    obtener_subcampo,
    obtener_subhabilidades,
)
from sigra.matriz_q import obtener_microhabilidades_de_pregunta
from sigra.trazas import nuevo_trace_id, registrar_evento

NOTA_ORIENTADORA = (
    "Este informe es un diagnóstico pedagógico orientador de inicio de año. "
    "No constituye una calificación oficial ni almacena datos personales del estudiante."
)

ESTADOS_CONSOLIDADOS = {
    "logrado_en_diagnostico",
    "recuperado_en_reforzamiento",
    "recuperado_tras_reforzamiento",
}
ESTADOS_CON_BRECHA = {
    "requiere_apoyo",
    "en_desarrollo_requiere_verificacion",
}

# Familias SIGRA incluidas en la Sesión 1 (eje numérico, racional y algebraico).
FAMILIAS_BLOQUE_SESION_1 = {
    "sentido_numerico_y_operaciones",
    "racionales_proporcionalidad_y_potencias",
    "patrones_algebra_y_funciones",
}

# Familias SIGRA incluidas en la Sesión 2 (geometría, medición y datos/azar).
FAMILIAS_BLOQUE_SESION_2 = {
    "espacio_formas_y_transformaciones",
    "magnitudes_y_geometria_metrica",
    "datos_estadistica_y_probabilidad",
}

# Etiquetas legibles para cada bloque de evaluación diagnóstica disponible.
ETIQUETAS_BLOQUE = {
    "completo": "Evaluación completa (todas las familias)",
    "sesion_1": "Sesión 1: Números, Racionales y Álgebra",
    "sesion_2": "Sesión 2: Geometría, Medición y Datos",
}


@dataclass
class EstadoOA:
    """Resumen acumulado de evidencias para un OA dentro de una sesión."""

    oa: str
    aciertos: int = 0
    errores: int = 0
    estado: str = "en_evaluacion"
    es_prerrequisito_reforzado: bool = False
    dificultad_detectada: str | None = None
    alternativos_explorados: list[str] = field(default_factory=list)
    habilidades_fundamentales_ingreso: list[str] = field(default_factory=list)


def _calcular_max_descensos_por_rama(
    max_preguntas: int,
    max_descensos_por_rama: int | None,
) -> int:
    """Calcula el límite de descensos por rama de entrada para equilibrar familias."""
    if max_descensos_por_rama is not None:
        return max(1, int(max_descensos_por_rama))
    if max_preguntas <= 10:
        return 2
    if max_preguntas >= 20:
        return 4
    return 3


@dataclass
class SesionDiagnostica:
    """Estado en memoria de una sesión diagnóstica y de reforzamiento adaptativo."""

    sesion_id: str
    curso_estudiante: int
    max_preguntas: int
    cola_oas: list[str]
    oas_entrada: set[str] = field(default_factory=set)
    oas_entrada_orden: list[str] = field(default_factory=list)
    modalidad: str = "breve"
    bloque: str = "completo"
    bloque_etiqueta: str = ETIQUETAS_BLOQUE["completo"]
    max_descensos_por_rama: int = 2
    rama_por_oa: dict[str, str] = field(default_factory=dict)
    descensos_por_rama: dict[str, int] = field(default_factory=dict)
    descensos_detectados: list[dict] = field(default_factory=list)
    pila_retorno: list[str] = field(default_factory=list)
    retornos_por_oa: dict[str, int] = field(default_factory=dict)
    oa_actual: str | None = None
    pregunta_actual: dict | None = None
    preguntas_usadas: set[str] = field(default_factory=set)
    oas_cerrados: set[str] = field(default_factory=set)
    estados_oa: dict[str, EstadoOA] = field(default_factory=dict)
    orden_ruta: list[str] = field(default_factory=list)
    evidencias: list[dict] = field(default_factory=list)
    bitacora_decisiones: list[dict] = field(default_factory=list)
    finalizada: bool = False
    motivo_cierre: str = ""
    trace_id: str = ""


class MotorDiagnosticoAdaptativo:
    """Orquesta selección, corrección, retroceso a previos, alternativos y retorno al OA."""

    def __init__(self, banco: list[dict] | None = None) -> None:
        self._banco = BANCO_PREGUNTAS if banco is None else banco
        self._sesiones: dict[str, SesionDiagnostica] = {}

    def iniciar_sesion(
        self,
        curso: int,
        max_preguntas: int = 10,
        oas_iniciales: list[str] | None = None,
        max_descensos_por_rama: int | None = None,
        bloque: str = "completo",
    ) -> dict:
        """Inicia una sesión para `curso` (1..8) manteniendo separado el nivel del contenido."""
        if bloque not in ETIQUETAS_BLOQUE:
            raise ValueError(
                f"Bloque de evaluación inválido: '{bloque}'. "
                f"Valores permitidos: {', '.join(ETIQUETAS_BLOQUE.keys())}."
            )

        trace_id = nuevo_trace_id()
        sesion_id = uuid.uuid4().hex[:10]
        oas_entrada = list(oas_iniciales) if oas_iniciales else obtener_oas_de_entrada(curso)

        if bloque in {"sesion_1", "sesion_2"}:
            familias_bloque = (
                FAMILIAS_BLOQUE_SESION_1
                if bloque == "sesion_1"
                else FAMILIAS_BLOQUE_SESION_2
            )
            oas_filtrados = [
                oa for oa in oas_entrada if obtener_familia_principal(oa) in familias_bloque
            ]
            if not oas_filtrados:
                oas_con_banco = self._oas_disponibles_en_banco()
                for curso_fallback in range(curso - 1, 0, -1):
                    candidatos_fallback = [
                        codigo
                        for codigo, ficha in MAPA_CURRICULAR.items()
                        if ficha.get("curso") == curso_fallback
                        and obtener_familia_principal(codigo) in familias_bloque
                        and codigo in oas_con_banco
                    ]
                    if candidatos_fallback:
                        oas_filtrados = candidatos_fallback
                        break
                if not oas_filtrados:
                    oas_filtrados = [
                        codigo
                        for codigo, ficha in MAPA_CURRICULAR.items()
                        if ficha.get("curso") == curso
                        and obtener_familia_principal(codigo) in familias_bloque
                        and codigo in oas_con_banco
                    ]
            oas_entrada = oas_filtrados

        modalidad = "breve" if max_preguntas <= 10 else "completa"
        limite_descensos = _calcular_max_descensos_por_rama(max_preguntas, max_descensos_por_rama)

        sesion = SesionDiagnostica(
            sesion_id=sesion_id,
            curso_estudiante=curso,
            max_preguntas=max_preguntas,
            cola_oas=list(oas_entrada),
            oas_entrada=set(oas_entrada),
            oas_entrada_orden=list(oas_entrada),
            modalidad=modalidad,
            bloque=bloque,
            bloque_etiqueta=ETIQUETAS_BLOQUE[bloque],
            max_descensos_por_rama=limite_descensos,
            rama_por_oa={oa_cod: oa_cod for oa_cod in oas_entrada},
            trace_id=trace_id,
        )
        self._avanzar_siguiente_pregunta(sesion)
        self._sesiones[sesion_id] = sesion

        registrar_evento(
            "diagnostico_iniciado",
            curso=curso,
            max_preguntas=max_preguntas,
            modalidad=modalidad,
            bloque=bloque,
            max_descensos_por_rama=limite_descensos,
            oa_inicial=sesion.oa_actual,
        )
        return self._estado_publico(sesion)

    def obtener_sesion(self, sesion_id: str) -> SesionDiagnostica:
        """Recupera una sesión activa o finalizada por su identificador."""
        if sesion_id not in self._sesiones:
            raise KeyError(f"No existe una sesión diagnóstica con id '{sesion_id}'.")
        return self._sesiones[sesion_id]

    def registrar_respuesta(
        self,
        sesion_id: str,
        respuesta: str = "",
        desarrollo_escrito: str | None = None,
        tipo_respuesta: str | None = None,
    ) -> dict:
        """Evalúa la respuesta, clasifica tipo/distractor y decide confirmar, retroceder o avanzar."""
        sesion = self.obtener_sesion(sesion_id)
        if sesion.finalizada or sesion.pregunta_actual is None or sesion.oa_actual is None:
            raise ValueError("La sesión diagnóstica ya finalizó. Consulta su resultado.")

        pregunta = sesion.pregunta_actual
        oa = sesion.oa_actual
        respuesta_texto = respuesta if isinstance(respuesta, str) else ""
        tipo_resp = clasificar_tipo_respuesta(respuesta_texto, tipo_respuesta)

        if tipo_resp in {"omision", "no_se"}:
            es_correcta = False
            info_error = None
            codigo_error = None
            tipo_error = None
            dificultad_matematica = (
                "Respuesta omitida o declarada como 'No sé'; requiere exploración guiada."
            )
        else:
            verificacion = verificar_respuesta(pregunta, respuesta_texto)
            es_correcta = bool(verificacion["es_correcta"])
            info_error = verificacion["diagnostico_error"]
            codigo_error = info_error.get("codigo_error") if info_error else None
            tipo_error = info_error["tipo_error"] if info_error else None
            dificultad_matematica = info_error.get("dificultad_matematica") if info_error else None

        desarrollo_limpio = (
            desarrollo_escrito.strip() if isinstance(desarrollo_escrito, str) else None
        )
        desarrollo_limpio = desarrollo_limpio or None
        microhabilidades_pregunta = obtener_microhabilidades_de_pregunta(pregunta["id"])

        sesion.preguntas_usadas.add(pregunta["id"])
        sesion.evidencias.append(
            {
                "pregunta_id": pregunta["id"],
                "oa": oa,
                "curso_contenido": obtener_oa(oa)["curso"],
                "variante": pregunta["variante"],
                "enunciado": pregunta["enunciado"],
                "respuesta_recibida": respuesta_texto.strip(),
                "respuesta_esperada": pregunta["respuesta_modelo"],
                "tipo_respuesta": tipo_resp,
                "es_correcta": es_correcta,
                "codigo_error": codigo_error,
                "tipo_error": tipo_error,
                "dificultad_matematica": dificultad_matematica,
                "oa_retroceso_sugerido": info_error.get("oa_retroceso") if info_error else None,
                "desarrollo_escrito": desarrollo_limpio,
                "microhabilidades": microhabilidades_pregunta,
            }
        )
        paso_actual = len(sesion.evidencias)

        def _anotar_decision(decision: str, justificacion: str) -> None:
            sesion.bitacora_decisiones.append(
                {
                    "paso": paso_actual,
                    "oa": oa,
                    "pregunta_id": pregunta["id"],
                    "tipo_respuesta": tipo_resp,
                    "es_correcta": es_correcta,
                    "decision": decision,
                    "justificacion": justificacion,
                }
            )

        registro_oa = sesion.estados_oa[oa]
        if dificultad_matematica:
            registro_oa.dificultad_detectada = dificultad_matematica
        if not es_correcta and obtener_retroceso_principal(oa) is None:
            registro_oa.habilidades_fundamentales_ingreso = (
                obtener_habilidades_fundamentales_ingreso(oa)
            )

        # Caso especial: verificación de retorno al OA original tras recuperar un prerrequisito.
        if pregunta.get("es_retorno_reforzamiento"):
            if es_correcta:
                registro_oa.aciertos += 1
                registro_oa.estado = "recuperado_tras_reforzamiento"
                sesion.oas_cerrados.add(oa)
                _anotar_decision(
                    "recuperado_tras_reforzamiento",
                    f"Acierto en verificación de retorno para {oa}; aprendizaje recuperado.",
                )
            else:
                registro_oa.errores += 1
                # Exploración de prerrequisitos alternativos si la ruta principal no explicó la brecha.
                alternativo = self._seleccionar_prerrequisito_alternativo(oa, info_error, sesion)
                if alternativo is not None and len(sesion.evidencias) < sesion.max_preguntas:
                    registro_oa.alternativos_explorados.append(alternativo)
                    registro_oa.estado = "en_evaluacion"
                    if oa not in sesion.pila_retorno and sesion.retornos_por_oa.get(oa, 0) < 2:
                        sesion.pila_retorno.append(oa)
                    if alternativo not in sesion.estados_oa:
                        sesion.estados_oa[alternativo] = EstadoOA(
                            oa=alternativo,
                            es_prerrequisito_reforzado=True,
                        )
                    rama_raiz = sesion.rama_por_oa.get(oa, oa)
                    sesion.rama_por_oa[alternativo] = rama_raiz
                    sesion.descensos_detectados.append(
                        {
                            "desde_oa": oa,
                            "desde_curso": obtener_oa(oa)["curso"],
                            "hacia_oa": alternativo,
                            "hacia_curso": obtener_oa(alternativo)["curso"],
                            "motivo": "Error en verificación de retorno; exploración de prerrequisito alternativo.",
                        }
                    )
                    sesion.cola_oas.insert(0, alternativo)
                    _anotar_decision(
                        f"descenso_alternativo:{alternativo}",
                        f"Fallo en verificación de retorno para {oa} ({tipo_resp}); exploración del prerrequisito alternativo {alternativo}.",
                    )
                else:
                    registro_oa.estado = "requiere_apoyo"
                    sesion.oas_cerrados.add(oa)
                    _anotar_decision(
                        "cierre_requiere_apoyo",
                        f"Fallo en verificación de retorno para {oa} ({tipo_resp}) sin prerrequisito alternativo disponible; cierre como requiere_apoyo.",
                    )

            sesion.oa_actual = None
            sesion.pregunta_actual = None
            self._avanzar_siguiente_pregunta(sesion)
            return self._construir_respuesta_turno(
                sesion,
                pregunta,
                oa,
                es_correcta,
                info_error,
                tipo_respuesta=tipo_resp,
                dificultad_matematica=dificultad_matematica,
            )

        if es_correcta:
            registro_oa.aciertos += 1
        else:
            registro_oa.errores += 1

        total_intentos = registro_oa.aciertos + registro_oa.errores

        # Paso 1: primer intento en el OA.
        # - En OA de entrada: nunca desciende con 1 error; siempre presenta variante B.
        # - En OA prerrequisito: si acierta variante A, siempre presenta variante B (2/2 para
        #   consolidar). Si falla variante A y hay un prerrequisito inferior evaluable dentro
        #   del límite de la rama, aplica descenso ágil de inmediato.
        if total_intentos == 1:
            if len(sesion.evidencias) >= sesion.max_preguntas:
                registro_oa.estado = "evidencia_insuficiente"
                sesion.oas_cerrados.add(oa)
                sesion.oa_actual = None
                sesion.pregunta_actual = None
                sesion.finalizada = True
                sesion.motivo_cierre = "limite_preguntas_alcanzado"
                self._consolidar_estados_pendientes_al_cierre(sesion)
                _anotar_decision(
                    "cierre_limite_preguntas",
                    f"Se alcanzó el límite de {sesion.max_preguntas} preguntas tras el primer intento en {oa}; cierre como evidencia_insuficiente.",
                )
            else:
                es_prerrequisito = oa not in sesion.oas_entrada
                if es_prerrequisito and not es_correcta:
                    rama_raiz = sesion.rama_por_oa.get(oa, oa)
                    descensos_en_rama = sesion.descensos_por_rama.get(rama_raiz, 0)
                    if descensos_en_rama < sesion.max_descensos_por_rama:
                        pendientes_nuevos, _ = self._seleccionar_prerrequisitos_evaluables(
                            oa, info_error, sesion
                        )
                        if pendientes_nuevos:
                            registro_oa.estado = "requiere_apoyo"
                            self._registrar_descenso(
                                sesion=sesion,
                                oa_origen=oa,
                                oa_destino=pendientes_nuevos[0],
                                rama_raiz=rama_raiz,
                                dificultad_matematica=dificultad_matematica,
                                es_agil=True,
                            )
                            _anotar_decision(
                                f"descenso_agil:{pendientes_nuevos[0]}",
                                f"Fallo en primer intento de prerrequisito {oa} ({tipo_resp}); descenso ágil hacia {pendientes_nuevos[0]}.",
                            )
                            sesion.oas_cerrados.add(oa)
                            sesion.oa_actual = None
                            sesion.pregunta_actual = None
                            self._avanzar_siguiente_pregunta(sesion)
                            return self._construir_respuesta_turno(
                                sesion,
                                pregunta,
                                oa,
                                es_correcta,
                                info_error,
                                tipo_respuesta=tipo_resp,
                                dificultad_matematica=dificultad_matematica,
                            )

                variante = obtener_siguiente_pregunta_para_oa(oa, sesion.preguntas_usadas, self._banco)
                if variante is not None:
                    sesion.pregunta_actual = variante
                    _anotar_decision(
                        "confirmar_variante_mismo_oa",
                        (
                            f"Primer intento en {oa} ({'acierto' if es_correcta else tipo_resp}); "
                            f"se presenta variante {variante['variante']} del mismo OA para confirmar evidencia."
                        ),
                    )
                else:
                    registro_oa.estado = "evidencia_insuficiente"
                    sesion.oas_cerrados.add(oa)
                    sesion.oa_actual = None
                    sesion.pregunta_actual = None
                    self._avanzar_siguiente_pregunta(sesion)
                    _anotar_decision(
                        "cierre_evidencia_insuficiente",
                        f"Sin variante adicional disponible en {oa} tras el primer intento; cierre como evidencia_insuficiente.",
                    )
        else:
            # Paso 2: con 2 intentos en el OA clasificamos y aplicamos retroceso o retorno.
            if registro_oa.aciertos == 2:
                if registro_oa.es_prerrequisito_reforzado:
                    registro_oa.estado = "recuperado_en_reforzamiento"
                    # Al recuperar el OA previo, programamos el regreso al OA original en la pila.
                    if sesion.pila_retorno:
                        oa_origen = sesion.pila_retorno.pop()
                        if sesion.retornos_por_oa.get(oa_origen, 0) < 2:
                            sesion.retornos_por_oa[oa_origen] = (
                                sesion.retornos_por_oa.get(oa_origen, 0) + 1
                            )
                            sesion.cola_oas.insert(0, f"RETORNO::{oa_origen}")
                            _anotar_decision(
                                f"retorno_a_oa:{oa_origen}",
                                f"Prerrequisito {oa} consolidado (2/2); se programa verificación de retorno en {oa_origen}.",
                            )
                        else:
                            _anotar_decision(
                                "prerrequisito_recuperado",
                                f"Prerrequisito {oa} consolidado (2/2); límite de retornos alcanzado para {oa_origen}.",
                            )
                    else:
                        _anotar_decision(
                            "prerrequisito_recuperado",
                            f"Prerrequisito {oa} consolidado con 2/2 aciertos.",
                        )
                else:
                    registro_oa.estado = "logrado_en_diagnostico"
                    _anotar_decision(
                        "oa_logrado",
                        f"OA de entrada {oa} consolidado con 2/2 aciertos.",
                    )
            elif registro_oa.errores == 2:
                registro_oa.estado = "requiere_apoyo"
                if obtener_retroceso_principal(oa) is None:
                    # OA fundacional: registramos habilidades fundamentales de ingreso.
                    registro_oa.habilidades_fundamentales_ingreso = (
                        obtener_habilidades_fundamentales_ingreso(oa)
                    )

                rama_raiz = sesion.rama_por_oa.get(oa, oa)
                descensos_en_rama = sesion.descensos_por_rama.get(rama_raiz, 0)

                # Respetamos el límite de descensos por rama para equilibrar la evaluación
                # entre las distintas familias de entrada del curso.
                if (
                    descensos_en_rama < sesion.max_descensos_por_rama
                    and len(sesion.evidencias) < sesion.max_preguntas
                ):
                    pendientes_nuevos, sin_prerrequisito_evaluable = (
                        self._seleccionar_prerrequisitos_evaluables(oa, info_error, sesion)
                    )
                    if sin_prerrequisito_evaluable:
                        registro_oa.estado = "evidencia_insuficiente"
                        _anotar_decision(
                            "cierre_evidencia_insuficiente",
                            f"Dificultad persistente (0/2) en {oa} sin prerrequisito evaluable en el banco.",
                        )
                    elif pendientes_nuevos:
                        # Bajamos primero por el prerrequisito más prioritario (error o principal),
                        # dejando los alternativos disponibles si el retorno posterior vuelve a fallar.
                        self._registrar_descenso(
                            sesion=sesion,
                            oa_origen=oa,
                            oa_destino=pendientes_nuevos[0],
                            rama_raiz=rama_raiz,
                            dificultad_matematica=dificultad_matematica,
                            es_agil=False,
                        )
                        _anotar_decision(
                            f"descenso_prerrequisito:{pendientes_nuevos[0]}",
                            f"Dificultad persistente (0/2) en {oa}; descenso hacia el prerrequisito {pendientes_nuevos[0]}.",
                        )
                    else:
                        _anotar_decision(
                            "cierre_requiere_apoyo",
                            f"Dificultad persistente (0/2) en {oa} sin prerrequisitos pendientes nuevos; cierre como requiere_apoyo.",
                        )
                else:
                    _anotar_decision(
                        "cierre_requiere_apoyo",
                        f"Dificultad persistente (0/2) en {oa}; cierre como requiere_apoyo respetando presupuesto de rama/sesión.",
                    )
            else:
                registro_oa.estado = "en_desarrollo_requiere_verificacion"
                _anotar_decision(
                    "en_desarrollo_requiere_verificacion",
                    f"Evidencia mixta (1 acierto y 1 fallo) en {oa}; requiere verificación docente.",
                )

            sesion.oas_cerrados.add(oa)
            sesion.oa_actual = None
            sesion.pregunta_actual = None
            self._avanzar_siguiente_pregunta(sesion)

        return self._construir_respuesta_turno(
            sesion,
            pregunta,
            oa,
            es_correcta,
            info_error,
            tipo_respuesta=tipo_resp,
            dificultad_matematica=dificultad_matematica,
        )

    def _registrar_descenso(
        self,
        sesion: SesionDiagnostica,
        oa_origen: str,
        oa_destino: str,
        rama_raiz: str,
        dificultad_matematica: str | None,
        es_agil: bool,
    ) -> None:
        """Registra un descenso hacia `oa_destino`, actualiza contadores de rama y pila de retorno."""
        descensos_en_rama = sesion.descensos_por_rama.get(rama_raiz, 0)
        sesion.descensos_por_rama[rama_raiz] = descensos_en_rama + 1
        sesion.rama_por_oa[oa_destino] = rama_raiz
        if es_agil:
            motivo_descenso = (
                f"Descenso ágil en prerrequisito (0/1): {dificultad_matematica}"
                if dificultad_matematica
                else "Descenso ágil en prerrequisito (0/1); retroceso al siguiente nivel inferior."
            )
        else:
            motivo_descenso = (
                f"Error reiterado (0/2): {dificultad_matematica}"
                if dificultad_matematica
                else "Error reiterado (0/2); descenso al prerrequisito prioritario."
            )
        sesion.descensos_detectados.append(
            {
                "desde_oa": oa_origen,
                "desde_curso": obtener_oa(oa_origen)["curso"],
                "hacia_oa": oa_destino,
                "hacia_curso": obtener_oa(oa_destino)["curso"],
                "motivo": motivo_descenso,
            }
        )
        if oa_origen not in sesion.pila_retorno and sesion.retornos_por_oa.get(oa_origen, 0) < 2:
            sesion.pila_retorno.append(oa_origen)
        if oa_destino not in sesion.estados_oa:
            sesion.estados_oa[oa_destino] = EstadoOA(
                oa=oa_destino,
                es_prerrequisito_reforzado=True,
            )
        sesion.cola_oas.insert(0, oa_destino)

    def _oas_disponibles_en_banco(self) -> set[str]:
        """Devuelve el conjunto de OA que poseen al menos una pregunta en el banco activo."""
        return {p["oa"] for p in self._banco}

    def _seleccionar_prerrequisito_alternativo(
        self,
        oa: str,
        info_error: dict | None,
        sesion: SesionDiagnostica,
    ) -> str | None:
        """Elige un OA no visitado de `oa_retroceso_alternativos` cuando el retorno vuelve a fallar."""
        oas_disponibles = self._oas_disponibles_en_banco()
        excluidos = set(sesion.oas_cerrados) | set(sesion.cola_oas) | {oa}

        candidatos: list[str] = []
        if info_error and info_error.get("oa_retroceso_alternativo"):
            candidatos.append(str(info_error["oa_retroceso_alternativo"]))
        for alt in obtener_retrocesos_alternativos(oa):
            if alt not in candidatos:
                candidatos.append(alt)

        for cand in candidatos:
            if cand in MAPA_CURRICULAR and cand in oas_disponibles and cand not in excluidos:
                return cand
        return None

    def _seleccionar_prerrequisitos_evaluables(
        self,
        oa: str,
        info_error: dict | None,
        sesion: SesionDiagnostica,
    ) -> tuple[list[str], bool]:
        """Selecciona prerrequisitos evaluables usando el Mapa de Progresión Curricular SIGRA.

        Prioridad:
        (a) `oa_retroceso` detectado por distractor/error específico,
        (b) `oa_retroceso_principal`,
        (c) `oa_retroceso_alternativos`,
        (d) `prerrequisitos_directos` / `prerrequisitos_indirectos` mediante BFS sin ciclos.
        """
        ficha = obtener_oa(oa)
        ruta_error = obtener_ruta_retroceso_por_error(oa)
        tiene_prereqs_declarados = bool(
            ficha.get("oa_retroceso_principal")
            or ficha.get("oa_retroceso_alternativos")
            or ficha.get("prerrequisitos_directos")
            or ficha.get("prerrequisitos_indirectos")
            or ficha.get("oa_previos_indispensables")
            or ruta_error
        )
        if not tiene_prereqs_declarados:
            return [], False

        oas_disponibles = self._oas_disponibles_en_banco()
        oa_error_prioritario = None
        if info_error:
            oa_error_prioritario = info_error.get("oa_retroceso") or info_error.get(
                "oa_previo_sugerido"
            )
            if not oa_error_prioritario and info_error.get("codigo_error"):
                oa_error_prioritario = ruta_error.get(str(info_error["codigo_error"]))

        evaluables_totales = buscar_prerrequisitos_evaluables(
            oa,
            oas_disponibles=oas_disponibles,
            oas_excluidos=None,
            max_profundidad=4,
            oa_error_prioritario=oa_error_prioritario,
        )
        if not evaluables_totales:
            return [], True

        excluidos = set(sesion.oas_cerrados) | set(sesion.cola_oas) | {oa}
        evaluables_disponibles = buscar_prerrequisitos_evaluables(
            oa,
            oas_disponibles=oas_disponibles,
            oas_excluidos=excluidos,
            max_profundidad=4,
            oa_error_prioritario=oa_error_prioritario,
        )
        if not evaluables_disponibles:
            return [], False

        return evaluables_disponibles, False

    def _consolidar_estados_pendientes_al_cierre(self, sesion: SesionDiagnostica) -> None:
        """Cierra de forma coherente cualquier OA que haya quedado en evaluación al terminar."""
        for est in sesion.estados_oa.values():
            if est.estado == "en_evaluacion":
                if est.errores >= 2:
                    est.estado = "requiere_apoyo"
                elif est.aciertos + est.errores == 1:
                    est.estado = "evidencia_insuficiente"
                else:
                    est.estado = "en_desarrollo_requiere_verificacion"

    def _construir_respuesta_turno(
        self,
        sesion: SesionDiagnostica,
        pregunta: dict,
        oa: str,
        es_correcta: bool,
        info_error: dict | None,
        tipo_respuesta: str = "respuesta",
        dificultad_matematica: str | None = None,
    ) -> dict:
        registrar_evento(
            "diagnostico_respuesta",
            curso=sesion.curso_estudiante,
            oa=oa,
            nivel_contenido=obtener_oa(oa)["curso"],
            es_correcta=es_correcta,
            tipo_respuesta=tipo_respuesta,
            preguntas_respondidas=len(sesion.evidencias),
            finalizada=sesion.finalizada,
        )
        estado = self._estado_publico(sesion)
        dificultad_final = (
            dificultad_matematica
            if dificultad_matematica is not None
            else (info_error.get("dificultad_matematica") if info_error else None)
        )
        estado["ultima_evaluacion"] = {
            "pregunta_id": pregunta["id"],
            "oa": oa,
            "tipo_respuesta": tipo_respuesta,
            "es_correcta": es_correcta,
            "respuesta_esperada": pregunta["respuesta_modelo"],
            "pista": None if es_correcta else pregunta.get("pista"),
            "codigo_error": info_error.get("codigo_error") if info_error else None,
            "tipo_error": info_error["tipo_error"] if info_error else None,
            "dificultad_matematica": dificultad_final,
            "estrategia_superacion": info_error["estrategia_superacion"] if info_error else None,
            "oa_retroceso_sugerido": info_error.get("oa_retroceso") if info_error else None,
            "fuente_diagnostico": info_error.get("fuente_diagnostico") if info_error else None,
        }
        return estado

    def _avanzar_siguiente_pregunta(self, sesion: SesionDiagnostica) -> None:
        """Elige el siguiente OA (o verificación de retorno) respetando límites anti-ciclo."""
        if len(sesion.evidencias) >= sesion.max_preguntas:
            sesion.finalizada = True
            sesion.motivo_cierre = "limite_preguntas_alcanzado"
            sesion.oa_actual = None
            sesion.pregunta_actual = None
            self._consolidar_estados_pendientes_al_cierre(sesion)
            return

        while sesion.cola_oas:
            siguiente = sesion.cola_oas.pop(0)

            # Manejo explícito del regreso progresivo al OA original tras recuperar un previo.
            if siguiente.startswith("RETORNO::"):
                oa_origen = siguiente.split("RETORNO::", 1)[1]
                pregunta_ret = obtener_pregunta_retorno_oa(oa_origen, sesion.preguntas_usadas)
                if pregunta_ret is not None:
                    sesion.orden_ruta.append(f"{oa_origen} (retorno)")
                    sesion.oa_actual = oa_origen
                    sesion.pregunta_actual = pregunta_ret
                    return
                # Si no quedan preguntas de retorno para ese OA, lo cerramos de forma segura.
                if oa_origen in sesion.estados_oa and sesion.estados_oa[oa_origen].estado == "en_evaluacion":
                    sesion.estados_oa[oa_origen].estado = "requiere_apoyo"
                sesion.oas_cerrados.add(oa_origen)
                continue

            if siguiente in sesion.oas_cerrados:
                continue
            if siguiente not in sesion.estados_oa:
                sesion.estados_oa[siguiente] = EstadoOA(oa=siguiente)
            if siguiente not in sesion.orden_ruta:
                sesion.orden_ruta.append(siguiente)

            pregunta = obtener_siguiente_pregunta_para_oa(
                siguiente, sesion.preguntas_usadas, self._banco
            )
            if pregunta is None:
                sesion.estados_oa[siguiente].estado = "evidencia_insuficiente"
                sesion.oas_cerrados.add(siguiente)
                continue

            sesion.oa_actual = siguiente
            sesion.pregunta_actual = pregunta
            return

        sesion.finalizada = True
        sesion.motivo_cierre = "ruta_completada"
        sesion.oa_actual = None
        sesion.pregunta_actual = None
        self._consolidar_estados_pendientes_al_cierre(sesion)

    def _pregunta_publica(self, sesion: SesionDiagnostica) -> dict | None:
        """Formatea la pregunta activa manteniendo separado el curso del estudiante y del contenido."""
        if sesion.pregunta_actual is None or sesion.oa_actual is None:
            return None
        ficha = obtener_oa(sesion.oa_actual)
        codigo = ficha["codigo"]
        familia_id = obtener_familia_principal(codigo)
        return {
            "pregunta_id": sesion.pregunta_actual["id"],
            "oa": codigo,
            "curso_oa": ficha["curso"],
            "curso_estudiante": sesion.curso_estudiante,
            "eje": ficha.get("eje_mineduc") or ficha["eje"],
            "eje_mineduc": ficha.get("eje_mineduc") or ficha["eje"],
            "habilidad": ficha["habilidad"],
            "familia_principal": familia_id,
            "familia_nombre": obtener_nombre_familia(familia_id),
            "subcampo": obtener_subcampo(codigo),
            "familias_aprendizaje": obtener_familias_aprendizaje(codigo),
            "habilidades_transversales": obtener_habilidades_transversales(codigo),
            "subhabilidades_evaluables": obtener_subhabilidades(codigo),
            "estado_validacion": ficha["estado_validacion"],
            "variante": sesion.pregunta_actual["variante"],
            "enunciado": sesion.pregunta_actual["enunciado"],
            "es_retorno_reforzamiento": bool(
                sesion.pregunta_actual.get("es_retorno_reforzamiento")
            ),
        }

    def _construir_desglose_sigra(
        self,
        sesion: SesionDiagnostica,
        oas_evaluados: list[dict],
    ) -> tuple[list[dict], list[dict], list[dict], list[str], list[dict]]:
        """Construye los reportes por familia diagnóstica SIGRA, habilidad, contenido y rutas."""
        agrupado_familia: dict[str, dict] = {}
        nivel_por_habilidad: list[dict] = []
        nivel_por_contenido: list[dict] = []
        familias_tocadas: set[str] = set()
        rutas_reforzamiento: list[dict] = []

        for item in oas_evaluados:
            codigo = item["oa"]
            ficha = obtener_oa(codigo)
            est = sesion.estados_oa[codigo]
            eje_mineduc = ficha.get("eje_mineduc") or ficha["eje"]
            familia_principal_id = obtener_familia_principal(codigo)
            familia_principal_nombre = obtener_nombre_familia(familia_principal_id)
            subcampo = obtener_subcampo(codigo)
            familias_ids = obtener_familias_aprendizaje(codigo)
            habilidades_transversales = obtener_habilidades_transversales(codigo)
            subhabilidades = obtener_subhabilidades(codigo)
            habilidades_ingreso = (
                list(est.habilidades_fundamentales_ingreso)
                if est.habilidades_fundamentales_ingreso
                else obtener_habilidades_fundamentales_ingreso(codigo)
            )

            for fam_id in familias_ids:
                fam_nombre = obtener_nombre_familia(fam_id)
                familias_tocadas.add(fam_nombre)
                grupo = agrupado_familia.setdefault(
                    fam_id,
                    {
                        "familia_id": fam_id,
                        "familia_nombre": fam_nombre,
                        "subcampos_evaluados": set(),
                        "oas_evaluados": [],
                        "oas_consolidados": [],
                        "oas_con_brecha": [],
                        "cursos_consolidados": [],
                        "estados": [],
                    },
                )
                if subcampo and fam_id == familia_principal_id:
                    grupo["subcampos_evaluados"].add(subcampo)
                grupo["oas_evaluados"].append(codigo)
                grupo["estados"].append(est.estado)
                if est.estado in ESTADOS_CONSOLIDADOS:
                    grupo["oas_consolidados"].append(codigo)
                    grupo["cursos_consolidados"].append(ficha["curso"])
                elif est.estado in ESTADOS_CON_BRECHA:
                    grupo["oas_con_brecha"].append(codigo)

            lista_habs = subhabilidades if subhabilidades else [ficha["habilidad"]]
            for hab in lista_habs:
                nivel_por_habilidad.append(
                    {
                        "habilidad": hab,
                        "habilidades_transversales": list(habilidades_transversales),
                        "oa": codigo,
                        "familia_nombre": familia_principal_nombre,
                        "subcampo": subcampo,
                        "curso_contenido": ficha["curso"],
                        "estado": est.estado,
                    }
                )

            nivel_por_contenido.append(
                {
                    "codigo": codigo,
                    "curso_contenido": ficha["curso"],
                    "eje_mineduc": eje_mineduc,
                    "familia_principal": familia_principal_id,
                    "familia_nombre": familia_principal_nombre,
                    "subcampo": subcampo,
                    "familias_aprendizaje": list(familias_ids),
                    "habilidades_transversales": list(habilidades_transversales),
                    "subhabilidades_evaluables": list(subhabilidades),
                    "estado": est.estado,
                    "dificultad_detectada": est.dificultad_detectada,
                    "habilidades_fundamentales_ingreso": list(habilidades_ingreso),
                    "estado_validacion": ficha["estado_validacion"],
                }
            )

            if est.estado in ESTADOS_CON_BRECHA:
                rutas_reforzamiento.append(
                    {
                        "oa": codigo,
                        "curso_oa": ficha["curso"],
                        "eje_mineduc": eje_mineduc,
                        "familia_principal": familia_principal_id,
                        "familia_nombre": familia_principal_nombre,
                        "subcampo": subcampo,
                        "estado": est.estado,
                        "dificultad_detectada": est.dificultad_detectada,
                        "oa_retroceso_principal": obtener_retroceso_principal(codigo),
                        "oa_retroceso_alternativos": obtener_retrocesos_alternativos(codigo),
                        "habilidades_fundamentales_ingreso": list(habilidades_ingreso),
                        "ejercicios_reforzamiento": obtener_ejercicios_reforzamiento(codigo),
                    }
                )

        nivel_por_familia: list[dict] = []
        for fam_id in sorted(agrupado_familia.keys(), key=lambda fid: agrupado_familia[fid]["familia_nombre"]):
            g = agrupado_familia[fam_id]
            consolidados = g["oas_consolidados"]
            con_brecha = g["oas_con_brecha"]
            nivel_alcanzado = max(g["cursos_consolidados"]) if g["cursos_consolidados"] else None

            if con_brecha and consolidados:
                estado_familia = "en_progreso_con_brechas"
            elif con_brecha:
                solo_verif = all(
                    e == "en_desarrollo_requiere_verificacion"
                    for e in g["estados"]
                    if e in ESTADOS_CON_BRECHA
                )
                estado_familia = "requiere_verificacion" if solo_verif else "requiere_apoyo"
            elif consolidados:
                estado_familia = "consolidado"
            else:
                estado_familia = "evidencia_insuficiente"

            if nivel_alcanzado is not None:
                etiqueta_nivel = f"{nivel_alcanzado}.º básico"
            elif con_brecha:
                etiqueta_nivel = "Sin nivel consolidado (requiere apoyo)"
            else:
                etiqueta_nivel = "Evidencia insuficiente"

            nivel_por_familia.append(
                {
                    "familia_id": g["familia_id"],
                    "familia_nombre": g["familia_nombre"],
                    "campo_matematico": g["familia_nombre"],
                    "subcampos_evaluados": sorted(g["subcampos_evaluados"]),
                    "nivel_alcanzado": nivel_alcanzado,
                    "nivel_alcanzado_etiqueta": etiqueta_nivel,
                    "estado": estado_familia,
                    "oas_evaluados": list(g["oas_evaluados"]),
                    "oas_consolidados": list(consolidados),
                    "oas_con_brecha": list(con_brecha),
                }
            )

        return (
            nivel_por_familia,
            nivel_por_habilidad,
            nivel_por_contenido,
            sorted(familias_tocadas),
            rutas_reforzamiento,
        )

    def construir_resultado(self, sesion_id: str) -> dict:
        """Genera el informe diagnóstico completo con ruta, evidencias, familias y punto de partida."""
        sesion = self.obtener_sesion(sesion_id)
        oas_evaluados: list[dict] = []
        aprendizajes_con_apoyo: list[dict] = []
        hay_evidencia_insuficiente = False

        vistos: set[str] = set()
        for paso in sesion.orden_ruta:
            codigo = paso.replace(" (retorno)", "")
            if codigo in vistos:
                continue
            vistos.add(codigo)
            est = sesion.estados_oa[codigo]
            ficha = obtener_oa(codigo)
            item = {
                "oa": codigo,
                "curso_oa": ficha["curso"],
                "eje": ficha.get("eje_mineduc") or ficha["eje"],
                "eje_mineduc": ficha.get("eje_mineduc") or ficha["eje"],
                "familia_principal": obtener_familia_principal(codigo),
                "familia_nombre": obtener_nombre_familia(obtener_familia_principal(codigo)),
                "subcampo": obtener_subcampo(codigo),
                "habilidad": ficha["habilidad"],
                "fuente_oficial": ficha["fuente_oficial"],
                "estado_validacion": ficha["estado_validacion"],
                "aciertos": est.aciertos,
                "errores": est.errores,
                "estado": est.estado,
            }
            oas_evaluados.append(item)
            if est.estado in ESTADOS_CON_BRECHA:
                aprendizajes_con_apoyo.append(item)
            if est.estado == "evidencia_insuficiente":
                hay_evidencia_insuficiente = True

        con_apoyo_firme = [x for x in aprendizajes_con_apoyo if x["estado"] == "requiere_apoyo"]
        if con_apoyo_firme:
            base = min(con_apoyo_firme, key=lambda x: x["curso_oa"])
            habs_ingreso = obtener_habilidades_fundamentales_ingreso(base["oa"])
            punto_partida = {
                "oa": base["oa"],
                "curso_oa": base["curso_oa"],
                "habilidad": base["habilidad"],
                "familia_principal": base["familia_principal"],
                "familia_nombre": base["familia_nombre"],
                "subcampo": base["subcampo"],
                "motivo": (
                    f"Se detectaron errores reiterados en {base['oa']} ({base['curso_oa']}.º básico). "
                    "Se sugiere iniciar el reforzamiento en este aprendizaje antes de avanzar."
                ),
                "habilidades_fundamentales_ingreso": habs_ingreso,
                "ejercicios_reforzamiento": obtener_ejercicios_reforzamiento(base["oa"]),
                "guia_nivel_md": MAPA_CURRICULAR[base["oa"]].get("guia_nivel_md"),
            }
            estado_global = "completado_con_brechas"
        elif aprendizajes_con_apoyo:
            base = min(aprendizajes_con_apoyo, key=lambda x: x["curso_oa"])
            habs_ingreso = obtener_habilidades_fundamentales_ingreso(base["oa"])
            punto_partida = {
                "oa": base["oa"],
                "curso_oa": base["curso_oa"],
                "habilidad": base["habilidad"],
                "familia_principal": base["familia_principal"],
                "familia_nombre": base["familia_nombre"],
                "subcampo": base["subcampo"],
                "motivo": (
                    f"Evidencia mixta (1 acierto y 1 error) en {base['oa']}. "
                    "Se sugiere verificación docente y práctica guiada."
                ),
                "habilidades_fundamentales_ingreso": habs_ingreso,
                "ejercicios_reforzamiento": obtener_ejercicios_reforzamiento(base["oa"]),
                "guia_nivel_md": MAPA_CURRICULAR[base["oa"]].get("guia_nivel_md"),
            }
            estado_global = "requiere_verificacion"
        elif hay_evidencia_insuficiente or not oas_evaluados:
            punto_partida = None
            estado_global = "evidencia_insuficiente"
        else:
            punto_partida = None
            estado_global = "aprendizajes_de_entrada_logrados"

        (
            nivel_por_familia,
            nivel_por_habilidad,
            nivel_por_contenido,
            familias_evaluadas,
            rutas_reforzamiento_sugeridas,
        ) = self._construir_desglose_sigra(sesion, oas_evaluados)

        oas_relevantes: list[str] = []
        for oa_cod in list(sesion.oas_entrada_orden) + [
            paso.replace(" (retorno)", "") for paso in sesion.orden_ruta
        ]:
            if oa_cod and oa_cod not in oas_relevantes:
                oas_relevantes.append(oa_cod)

        diagnostico_cognitivo = evaluar_diagnostico_cognitivo(
            curso_evaluado=sesion.curso_estudiante,
            oas_relevantes=oas_relevantes,
            evidencias=list(sesion.evidencias),
        )

        resultado = {
            "sesion_id": sesion.sesion_id,
            "curso_evaluado": sesion.curso_estudiante,
            "modalidad": sesion.modalidad,
            "bloque": sesion.bloque,
            "bloque_etiqueta": sesion.bloque_etiqueta,
            "finalizada": sesion.finalizada,
            "estado_diagnostico": estado_global,
            "motivo_cierre": sesion.motivo_cierre or "en_curso",
            "preguntas_respondidas": len(sesion.evidencias),
            "max_preguntas": sesion.max_preguntas,
            "max_descensos_por_rama": sesion.max_descensos_por_rama,
            "descensos_detectados": list(sesion.descensos_detectados),
            "ruta_recorrida": list(sesion.orden_ruta),
            "oas_evaluados": oas_evaluados,
            "evidencias": list(sesion.evidencias),
            "aprendizajes_con_apoyo": aprendizajes_con_apoyo,
            "punto_partida_sugerido": punto_partida,
            "nivel_por_familia": nivel_por_familia,
            "nivel_por_campo": list(nivel_por_familia),
            "nivel_por_habilidad": nivel_por_habilidad,
            "nivel_por_contenido": nivel_por_contenido,
            "familias_evaluadas": familias_evaluadas,
            "rutas_reforzamiento_sugeridas": rutas_reforzamiento_sugeridas,
            "diagnostico_cognitivo": diagnostico_cognitivo,
            "bitacora_decisiones": list(sesion.bitacora_decisiones),
            "nota_orientadora": NOTA_ORIENTADORA,
            "trace_id": sesion.trace_id,
        }
        resultado["informe_pedagogico"] = construir_informe_individual(resultado)
        return resultado

    def _estado_publico(self, sesion: SesionDiagnostica) -> dict:
        """Devuelve la vista actual de la sesión separando curso del estudiante y del contenido."""
        nivel_contenido = obtener_oa(sesion.oa_actual)["curso"] if sesion.oa_actual else None
        return {
            "sesion_id": sesion.sesion_id,
            "curso_evaluado": sesion.curso_estudiante,
            "modalidad": sesion.modalidad,
            "bloque": sesion.bloque,
            "bloque_etiqueta": sesion.bloque_etiqueta,
            "nivel_contenido_actual": nivel_contenido,
            "finalizada": sesion.finalizada,
            "preguntas_respondidas": len(sesion.evidencias),
            "max_preguntas": sesion.max_preguntas,
            "max_descensos_por_rama": sesion.max_descensos_por_rama,
            "descensos_detectados": list(sesion.descensos_detectados),
            "ruta_recorrida": list(sesion.orden_ruta),
            "pregunta_actual": self._pregunta_publica(sesion),
            "resultado": self.construir_resultado(sesion.sesion_id) if sesion.finalizada else None,
        }


motor_diagnostico_por_defecto = MotorDiagnosticoAdaptativo()
