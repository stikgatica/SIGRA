"""API FastAPI de SIGRA 2.0: diagnóstico adaptativo (1.º-8.º) + apoyo RAG posterior."""

from fastapi import Body, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from sigra.apoyo_auditivo import obtener_apoyo_auditivo_pregunta
from sigra.apoyo_segmentacion import obtener_segmentacion_pregunta
from sigra.modalidades_respuesta import obtener_modalidades_pregunta
from sigra.apoyos_pedagogicos import (
    construir_catalogo_revision_docente,
    obtener_apoyo_pregunta,
)
from sigra.banco_preguntas import BANCO_PREGUNTAS
from sigra.esquemas import (
    ConsultaEntrada,
    ErrorRespuesta,
    ExplicacionDiagnosticoEntrada,
    ExplicacionLocalEntrada,
    InformeGrupalEntrada,
    InicioDiagnosticoEntrada,
    PlanNivelacionGrupalEntrada,
    RespuestaConsulta,
    RespuestaDiagnosticoEntrada,
    SaludRespuesta,
    TemaDisponible,
)
from sigra.informes import construir_informe_grupal
from sigra.mapa_curricular import (
    EJES_OFICIALES_MINEDUC,
    FAMILIAS_SIGRA,
    HABILIDADES_TRANSVERSALES_MINEDUC,
    MAPA_CURRICULAR,
    NOMBRE_MAPA,
    RUTAS_ENTRADA_POR_CURSO,
    construir_grafo_visual_sigra,
    verificar_grafo_sin_ciclos,
)
from sigra.matriz_q import obtener_resumen_matriz_q
from sigra.motor import MotorNoDisponibleError, motor_por_defecto
from sigra.motor_adaptativo import motor_diagnostico_por_defecto
from sigra.rag import (
    CATALOGO_TEMAS,
    cargar_documentos_corpus,
    obtener_carpeta_indice,
)
from sigra.trazas import registrar_evento

app = FastAPI(
    title="SIGRA 2.0 API",
    description=(
        "Sistema Inteligente de Generación de Rutas de Aprendizaje: evaluación diagnóstica "
        "adaptativa de Matemática (1.º a 8.º básico) con reglas verificables y apoyo RAG posterior."
    ),
    version="2.0.0",
)


@app.exception_handler(RequestValidationError)
async def manejar_validacion(_request: Request, exc: RequestValidationError):
    """Devuelve 422 legible cuando faltan campos o hay tipos/rangos inválidos."""
    primer_error = exc.errors()[0] if exc.errors() else {}
    campo = ".".join(str(p) for p in primer_error.get("loc", [])) or "entrada"
    detalle = primer_error.get("msg", "datos inválidos")
    cuerpo = ErrorRespuesta(
        codigo="entrada_invalida",
        mensaje=f"Error en '{campo}': {detalle}",
    )
    return JSONResponse(status_code=422, content=cuerpo.model_dump())


@app.exception_handler(StarletteHTTPException)
async def manejar_http(_request: Request, exc: StarletteHTTPException):
    """Unifica errores HTTP comunes como 404 y 405."""
    mapa = {
        404: ("no_encontrado", "La ruta solicitada no existe en SIGRA 2.0."),
        405: ("metodo_no_permitido", "El método HTTP utilizado no está permitido en esta ruta."),
    }
    codigo, mensaje = mapa.get(exc.status_code, ("error_http", str(exc.detail)))
    cuerpo = ErrorRespuesta(codigo=codigo, mensaje=mensaje)
    return JSONResponse(status_code=exc.status_code, content=cuerpo.model_dump())


@app.exception_handler(MotorNoDisponibleError)
async def manejar_motor_no_disponible(_request: Request, exc: MotorNoDisponibleError):
    """Informa explícitamente 503 si falta clave o falla el motor RAG real."""
    cuerpo = ErrorRespuesta(codigo="motor_no_disponible", mensaje=str(exc))
    return JSONResponse(status_code=503, content=cuerpo.model_dump())


@app.exception_handler(Exception)
async def manejar_error_interno(_request: Request, exc: Exception):
    """Captura fallos inesperados sin filtrar claves ni trazas internas."""
    registrar_evento("error_interno_api", tipo_error=type(exc).__name__)
    cuerpo = ErrorRespuesta(
        codigo="error_interno",
        mensaje="Ocurrió un error interno al procesar la solicitud.",
    )
    return JSONResponse(status_code=500, content=cuerpo.model_dump())


@app.get("/salud", response_model=SaludRespuesta)
def salud():
    """Comprueba el estado de la API, el mapa curricular, el banco y el motor RAG de apoyo."""
    indice_sqlite = obtener_carpeta_indice() / "chroma.sqlite3"
    return SaludRespuesta(
        estado="ok",
        servicio="sigra-api",
        modo_rag=motor_por_defecto.modo_activo(),
        cursos_habilitados=sorted(RUTAS_ENTRADA_POR_CURSO.keys()),
        total_oas=len(MAPA_CURRICULAR),
        total_familias_sigra=len(FAMILIAS_SIGRA),
        total_preguntas=len(BANCO_PREGUNTAS),
        corpus_documentos=len(cargar_documentos_corpus()),
        indice_disponible=indice_sqlite.exists(),
        clave_gemini_configurada=motor_por_defecto.clave_gemini_disponible(),
    )


@app.get("/mapa-curricular")
def obtener_mapa_curricular(curso: int | None = Query(default=None, ge=1, le=8)):
    """Devuelve el mapa de progresión curricular verificado y las rutas de entrada por curso."""
    if curso is not None:
        oas_entrada = RUTAS_ENTRADA_POR_CURSO[curso]
        # Recolectamos el subgrafo alcanzable desde los OA de entrada de ese curso.
        visitados: list[str] = []
        pendientes = list(oas_entrada)
        while pendientes:
            actual = pendientes.pop(0)
            if actual in visitados:
                continue
            visitados.append(actual)
            pendientes.extend(MAPA_CURRICULAR[actual]["oa_previos_indispensables"])
        nodos = [MAPA_CURRICULAR[c] for c in visitados]
        return {
            "nombre_mapa": NOMBRE_MAPA,
            "curso_diagnostico": curso,
            "oas_entrada": oas_entrada,
            "grafo_sin_ciclos": verificar_grafo_sin_ciclos(),
            "total_familias_sigra": len(FAMILIAS_SIGRA),
            "familias_sigra": list(FAMILIAS_SIGRA.values()),
            "ejes_oficiales_mineduc": EJES_OFICIALES_MINEDUC,
            "habilidades_transversales_mineduc": HABILIDADES_TRANSVERSALES_MINEDUC,
            "nodos": nodos,
        }

    return {
        "nombre_mapa": NOMBRE_MAPA,
        "cursos_habilitados": sorted(RUTAS_ENTRADA_POR_CURSO.keys()),
        "rutas_entrada_por_curso": RUTAS_ENTRADA_POR_CURSO,
        "grafo_sin_ciclos": verificar_grafo_sin_ciclos(),
        "total_oas": len(MAPA_CURRICULAR),
        "total_familias_sigra": len(FAMILIAS_SIGRA),
        "familias_sigra": list(FAMILIAS_SIGRA.values()),
        "ejes_oficiales_mineduc": EJES_OFICIALES_MINEDUC,
        "habilidades_transversales_mineduc": HABILIDADES_TRANSVERSALES_MINEDUC,
        "nodos": list(MAPA_CURRICULAR.values()),
    }


@app.get("/mapa-curricular/grafo")
def obtener_grafo_mapa_curricular():
    """Devuelve el grafo liviano del mapa curricular SIGRA (familias, nodos y aristas)."""
    return construir_grafo_visual_sigra()


@app.get("/matriz-q")
def obtener_matriz_q(
    curso: int | None = Query(default=None, ge=1, le=8),
    oa: str | None = Query(default=None),
):
    """Devuelve el resumen de la Matriz Q y microhabilidades (global o filtrado por curso/OA)."""
    return obtener_resumen_matriz_q(curso=curso, oa=oa)


@app.get("/apoyos/{pregunta_id}")
def obtener_apoyo(pregunta_id: str):
    """Devuelve el apoyo pedagógico inclusivo determinista asociado a una pregunta, si existe."""
    apoyo = obtener_apoyo_pregunta(pregunta_id)
    return {
        "disponible": apoyo is not None,
        "apoyo": apoyo,
    }


@app.get("/apoyos/{pregunta_id}/auditivo")
def obtener_apoyo_auditivo(pregunta_id: str):
    """Devuelve la verbalización determinista segura para lectura auditiva de una pregunta."""
    return obtener_apoyo_auditivo_pregunta(pregunta_id)


@app.get("/apoyos/{pregunta_id}/segmentacion")
def obtener_apoyo_segmentacion(pregunta_id: str):
    """Devuelve la segmentación curada de instrucciones de una pregunta, si existe."""
    seg = obtener_segmentacion_pregunta(pregunta_id)
    return {
        "disponible": seg is not None,
        "segmentacion": seg,
    }


@app.get("/apoyos/{pregunta_id}/modalidades-respuesta")
def obtener_modalidades_respuesta(pregunta_id: str):
    """Devuelve las modalidades alternativas de respuesta compatibles con una pregunta."""
    mod = obtener_modalidades_pregunta(pregunta_id)
    return {
        "disponible": mod is not None,
        "modalidades": mod,
    }


@app.get("/docente/banco-apoyos")
def obtener_banco_apoyos_docente():
    """Devuelve el catálogo completo de 364 preguntas y apoyos para revisión docente (solo lectura)."""
    return construir_catalogo_revision_docente()


@app.post("/diagnosticos/iniciar")
def iniciar_diagnostico(datos: InicioDiagnosticoEntrada):
    """Inicia una evaluación diagnóstica adaptativa para un curso (1.º a 8.º básico)."""
    return motor_diagnostico_por_defecto.iniciar_sesion(
        curso=datos.curso,
        max_preguntas=datos.max_preguntas,
        max_descensos_por_rama=datos.max_descensos_por_rama,
        bloque=datos.bloque,
    )


@app.post("/diagnosticos/{sesion_id}/responder")
def responder_diagnostico(sesion_id: str, datos: RespuestaDiagnosticoEntrada):
    """Evalúa la respuesta del estudiante y entrega la siguiente pregunta o el informe final."""
    try:
        return motor_diagnostico_por_defecto.registrar_respuesta(
            sesion_id=sesion_id,
            respuesta=datos.respuesta,
            desarrollo_escrito=datos.desarrollo_escrito,
            tipo_respuesta=datos.tipo_respuesta,
        )
    except KeyError as exc:
        return JSONResponse(
            status_code=404,
            content=ErrorRespuesta(codigo="sesion_no_encontrada", mensaje=str(exc)).model_dump(),
        )
    except ValueError as exc:
        return JSONResponse(
            status_code=409,
            content=ErrorRespuesta(codigo="sesion_finalizada", mensaje=str(exc)).model_dump(),
        )


@app.post("/diagnosticos/informe-grupal")
def informe_grupal_diagnostico(entrada: InformeGrupalEntrada):
    """Construye el informe pedagógico grupal anónimo de un curso a partir de sesiones o resultados."""
    items: list[dict] = []
    for item in entrada.sesiones:
        if item.resultado is not None:
            resultado_sesion = item.resultado
        else:
            try:
                resultado_sesion = motor_diagnostico_por_defecto.construir_resultado(
                    str(item.sesion_id)
                )
            except KeyError as exc:
                return JSONResponse(
                    status_code=404,
                    content=ErrorRespuesta(
                        codigo="sesion_no_encontrada",
                        mensaje=str(exc),
                    ).model_dump(),
                )
        items.append(
            {
                "etiqueta_anonima": item.etiqueta_anonima,
                "resultado": resultado_sesion,
            }
        )
    return construir_informe_grupal(entrada.curso, items)


@app.post("/diagnosticos/plan-nivelacion", response_model=RespuestaConsulta)
def plan_nivelacion_grupal(entrada: PlanNivelacionGrupalEntrada):
    """Genera un plan de nivelación grupal con RAG/Gemini a partir del resumen anónimo del curso.

    Recibe parámetros pedagógicos y de calendarización sin datos personales y delega la
    redacción estructurada al motor RAG/Gemini.
    """
    # Delega la generación del plan grupal al motor RAG manteniendo el contrato RespuestaConsulta.
    respuesta_rag = motor_por_defecto.generar_plan_nivelacion_grupal(
        curso=entrada.curso,
        total_estudiantes=entrada.total_estudiantes,
        semanas=entrada.semanas,
        clases_por_semana=entrada.clases_por_semana,
        minutos_por_clase=entrada.minutos_por_clase,
        preguntas_diagnostico=entrada.preguntas_diagnostico,
        oas_prioritarios=entrada.oas_prioritarios,
        resumen_familias=entrada.resumen_familias,
        errores_frecuentes=entrada.errores_frecuentes,
        agrupamientos_resumen=entrada.agrupamientos_resumen,
    )
    return RespuestaConsulta(**respuesta_rag)


@app.get("/diagnosticos/{sesion_id}/resultado")
def resultado_diagnostico(sesion_id: str):
    """Devuelve el informe diagnóstico completo (ruta, OA evaluados, evidencias y punto de partida)."""
    try:
        return motor_diagnostico_por_defecto.construir_resultado(sesion_id)
    except KeyError as exc:
        return JSONResponse(
            status_code=404,
            content=ErrorRespuesta(codigo="sesion_no_encontrada", mensaje=str(exc)).model_dump(),
        )


def _obtener_desarrollo_escrito_sesion(
    evidencias: list[dict],
    oa_objetivo: str,
) -> str | None:
    """Busca el último desarrollo escrito guardado en el OA objetivo o en el último error."""
    for ev in reversed(evidencias):
        desarrollo = (ev.get("desarrollo_escrito") or "").strip()
        if ev.get("oa") == oa_objetivo and desarrollo:
            return desarrollo
    for ev in reversed(evidencias):
        desarrollo = (ev.get("desarrollo_escrito") or "").strip()
        if not ev.get("es_correcta") and desarrollo:
            return desarrollo
    return None


def _obtener_dificultad_detectada(
    nivel_por_contenido: list[dict],
    oa_objetivo: str,
) -> str | None:
    """Obtiene la dificultad matemática registrada para el OA objetivo si está disponible."""
    for item in nivel_por_contenido:
        if item.get("codigo") == oa_objetivo and item.get("dificultad_detectada"):
            return str(item["dificultad_detectada"])
    return None


def _extraer_evidencias_errores_sesion(evidencias: list[dict]) -> list[dict]:
    """Construye la lista de evidencias con error, 'No sé' u omisión a partir de la sesión."""
    etiquetas_resultado = {
        "no_se": "No sé",
        "omision": "Omisión",
    }
    errores: list[dict] = []
    for ev in evidencias:
        if ev.get("es_correcta"):
            continue
        tipo_resp = ev.get("tipo_respuesta")
        errores.append(
            {
                "oa": str(ev.get("oa") or ""),
                "variante": ev.get("variante"),
                "enunciado": str(ev.get("enunciado") or ""),
                "respuesta_estudiante": str(ev.get("respuesta_recibida") or ""),
                "respuesta_esperada": str(ev.get("respuesta_esperada") or ""),
                "resultado": etiquetas_resultado.get(tipo_resp, "Error"),
                "imagen_pizarra_base64": None,
            }
        )
        if len(errores) >= 12:
            break
    return errores


@app.post("/diagnosticos/{sesion_id}/explicacion", response_model=RespuestaConsulta)
def explicacion_post_diagnostico(
    sesion_id: str,
    entrada: ExplicacionDiagnosticoEntrada | None = Body(default=None),
):
    """Genera un mini-plan pedagógico posterior con RAG/Gemini para el punto de partida sugerido.

    Acepta opcionalmente desarrollo escrito, imagen PNG de pizarra y/o evidencias de errores.
    Importante: este endpoint NO altera la decisión diagnóstica ni el nivel calculado por reglas.
    """
    try:
        resultado = motor_diagnostico_por_defecto.construir_resultado(sesion_id)
    except KeyError as exc:
        return JSONResponse(
            status_code=404,
            content=ErrorRespuesta(codigo="sesion_no_encontrada", mensaje=str(exc)).model_dump(),
        )

    punto = resultado.get("punto_partida_sugerido")
    if not punto:
        return JSONResponse(
            status_code=409,
            content=ErrorRespuesta(
                codigo="sin_brecha_para_explicar",
                mensaje="Esta sesión no tiene un punto de partida con brecha para explicar.",
            ).model_dump(),
        )

    oa_objetivo = punto["oa"]
    desarrollo_escrito = entrada.desarrollo_escrito if entrada is not None else None
    if not desarrollo_escrito:
        desarrollo_escrito = _obtener_desarrollo_escrito_sesion(
            resultado.get("evidencias", []),
            oa_objetivo,
        )
    imagen_pizarra_base64 = entrada.imagen_pizarra_base64 if entrada is not None else None
    # Si no se enviaron evidencias explícitas, se reconstruyen desde los errores de la sesión.
    evidencias_errores = (
        [ev.model_dump() for ev in entrada.evidencias_errores]
        if entrada is not None
        else []
    )
    if not evidencias_errores:
        evidencias_errores = _extraer_evidencias_errores_sesion(
            resultado.get("evidencias", [])
        )
    dificultad_detectada = _obtener_dificultad_detectada(
        resultado.get("nivel_por_contenido", []),
        oa_objetivo,
    )

    pregunta_apoyo = f"Explica paso a paso cómo reforzar {oa_objetivo}: {punto['habilidad']}"
    respuesta_rag = motor_por_defecto.consultar(
        pregunta=pregunta_apoyo,
        curso=resultado["curso_evaluado"],
        k=3,
        formato="mini_plan",
        oa=oa_objetivo,
        desarrollo_escrito=desarrollo_escrito,
        imagen_pizarra_base64=imagen_pizarra_base64,
        dificultad_detectada=dificultad_detectada,
        evidencias_errores=evidencias_errores,
    )
    return RespuestaConsulta(**respuesta_rag)


@app.post("/diagnosticos/explicacion-local", response_model=RespuestaConsulta)
def explicacion_desde_informe_local(entrada: ExplicacionLocalEntrada):
    """Genera el mini-plan pedagógico con RAG/Gemini a partir de un informe .json local.

    No requiere que la sesión siga en memoria RAM del servidor (ideal para archivos .json
    recopilados desde otros PCs del colegio). Solo recibe datos pedagógicos anónimos.
    """
    evidencias_errores = [ev.model_dump() for ev in entrada.evidencias_errores]
    pregunta_apoyo = f"Explica paso a paso cómo reforzar {entrada.oa}: {entrada.habilidad}"
    respuesta_rag = motor_por_defecto.consultar(
        pregunta=pregunta_apoyo,
        curso=entrada.curso,
        k=3,
        formato="mini_plan",
        oa=entrada.oa,
        desarrollo_escrito=entrada.desarrollo_escrito,
        imagen_pizarra_base64=entrada.imagen_pizarra_base64,
        dificultad_detectada=entrada.dificultad_detectada,
        evidencias_errores=evidencias_errores,
    )
    return RespuestaConsulta(**respuesta_rag)


@app.get("/temas", response_model=list[TemaDisponible])
def listar_temas():
    """Devuelve los 6 temas del corpus utilizados para explicaciones pedagógicas posteriores."""
    return [
        TemaDisponible(
            archivo=item["archivo"],
            titulo=item["titulo"],
            cursos_sugeridos=item["cursos_sugeridos"],
        )
        for item in CATALOGO_TEMAS
    ]


@app.post("/consultas", response_model=RespuestaConsulta)
def crear_consulta(datos: ConsultaEntrada):
    """Endpoint auxiliar de apoyo pedagógico con RAG y fuentes (no decide nivel diagnóstico)."""
    resultado = motor_por_defecto.consultar(
        pregunta=datos.pregunta,
        curso=datos.curso,
        k=datos.k,
        formato=datos.formato,
    )
    return RespuestaConsulta(**resultado)
