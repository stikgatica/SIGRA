"""Generación de informes pedagógicos individuales y grupales para SIGRA 2.0.

Este módulo sintetiza los resultados producidos por `MotorDiagnosticoAdaptativo`
(con o sin el bloque opcional `diagnostico_cognitivo`) en reportes orientadores
para docentes:

- `construir_informe_individual(resultado)`: perfil pedagógico individual con
  fortalezas, microhabilidades por estado, brechas, prerrequisitos pendientes,
  posibles errores conceptuales, nivel referencial por familia matemática,
  rutas personalizadas de reforzamiento y recomendaciones docentes.
- `construir_informe_grupal(curso, sesiones_anonimas)`: panorama de curso
  exclusivamente con etiquetas anónimas, brechas comunes, errores frecuentes,
  agrupamientos flexibles por necesidad de aprendizaje y orientaciones de
  inicio de año.

Principio pedagógico central: SIGRA nunca clasifica globalmente a un estudiante
en un curso inferior por presentar dificultades en un único campo matemático.
"""

from __future__ import annotations

from collections import Counter, defaultdict

CRITERIO_NO_DEGRADACION_GLOBAL = (
    "SIGRA no clasifica globalmente a un estudiante en un curso inferior "
    "por presentar dificultades en un único campo matemático."
)

NOTA_PRIVACIDAD_GRUPAL = (
    "Informe grupal generado exclusivamente con etiquetas anónimas, "
    "sin datos personales identificables."
)

ESTADOS_OA_CONSOLIDADOS = {
    "logrado_en_diagnostico",
    "recuperado_en_reforzamiento",
    "recuperado_tras_reforzamiento",
    "logrado",
}

ESTADOS_OA_CON_BRECHA = {
    "requiere_apoyo",
    "en_desarrollo_requiere_verificacion",
    "requiere_reforzamiento",
    "en_desarrollo",
}

ESTADOS_MICROHABILIDAD = (
    "logrado",
    "en_desarrollo",
    "requiere_reforzamiento",
    "evidencia_insuficiente",
    "no_evaluado",
)

# Prioridad de consolidación cuando una misma microhabilidad aparece en más de un OA.
_PRIORIDAD_ESTADO_MICRO = {
    "requiere_reforzamiento": 4,
    "en_desarrollo": 3,
    "logrado": 2,
    "evidencia_insuficiente": 1,
    "no_evaluado": 0,
}

_RESPUESTAS_OMISION = {
    "",
    "no se",
    "no sé",
    "no_se",
    "nose",
    "omision",
    "omisión",
    "sin respuesta",
    "ns/nr",
    "-",
}


def _normalizar_estado_microhabilidad(estado: str | None) -> str:
    """Mapea un estado de OA o microhabilidad a uno de los 5 estados canónicos."""
    if not estado:
        return "no_evaluado"
    clave = str(estado).strip().lower()
    if clave in ESTADOS_MICROHABILIDAD:
        return clave
    if clave in ESTADOS_OA_CONSOLIDADOS:
        return "logrado"
    if clave in {"en_desarrollo_requiere_verificacion", "en_progreso", "en_progreso_con_brechas", "requiere_verificacion"}:
        return "en_desarrollo"
    if clave in {"requiere_apoyo", "con_brecha", "no_logrado"}:
        return "requiere_reforzamiento"
    if clave in {"evidencia_insuficiente", "en_evaluacion"}:
        return "evidencia_insuficiente"
    return "no_evaluado"


def _es_omision_o_no_se(evidencia: dict) -> bool:
    """Detecta si una evidencia corresponde a omisión o respuesta 'no sé'."""
    tipo_resp = str(evidencia.get("tipo_respuesta") or "").strip().lower()
    if tipo_resp in {"omision", "no_se"}:
        return True
    respuesta = str(
        evidencia.get("respuesta_recibida")
        or evidencia.get("respuesta_estudiante")
        or ""
    ).strip().lower()
    tipo_error = str(evidencia.get("tipo_error") or "").strip().lower()
    codigo_error = str(evidencia.get("codigo_error") or "").strip().lower()
    if respuesta in _RESPUESTAS_OMISION:
        return True
    if any(tok in tipo_error for tok in ("omision", "omisión", "no_se", "no se", "sin_respuesta")):
        return True
    if any(tok in codigo_error for tok in ("omision", "no_se", "sin_respuesta")):
        return True
    return False


def _agregar_unico(lista: list[str], texto: str | None) -> None:
    """Agrega un texto limpio a `lista` evitando duplicados insensibles a mayúsculas."""
    if not texto:
        return
    limpio = str(texto).strip()
    if not limpio:
        return
    normalizados = {item.lower() for item in lista}
    if limpio.lower() not in normalizados:
        lista.append(limpio)


def _extraer_microhabilidades_por_estado(resultado: dict) -> dict:
    """Extrae y agrupa microhabilidades en los 5 estados pedagógicos canónicos.

    Si `resultado` contiene el bloque `diagnostico_cognitivo`, prioriza esa
    información; en caso contrario, deriva el desglose desde `nivel_por_contenido`,
    `nivel_por_habilidad` y `oas_evaluados`.
    """
    por_clave: dict[tuple[str, str], dict] = {}

    def _registrar(micro: str, estado: str | None, oa: str | None = None, familia: str | None = None) -> None:
        nombre = str(micro or "").strip()
        if not nombre:
            return
        est_norm = _normalizar_estado_microhabilidad(estado)
        oa_cod = str(oa or "").strip()
        clave = (nombre.lower(), oa_cod.lower())
        registro = {
            "microhabilidad": nombre,
            "estado": est_norm,
            "oa": oa_cod or None,
            "familia_nombre": familia or None,
        }
        previo = por_clave.get(clave)
        if previo is None or _PRIORIDAD_ESTADO_MICRO[est_norm] > _PRIORIDAD_ESTADO_MICRO[previo["estado"]]:
            por_clave[clave] = registro

    diag_cog = resultado.get("diagnostico_cognitivo")
    fuente_cognitiva_usada = False
    nombres_familia_por_id = {
        fam.get("familia_id"): fam.get("familia_nombre")
        for fam in (resultado.get("nivel_por_familia") or [])
        if isinstance(fam, dict) and fam.get("familia_id") and fam.get("familia_nombre")
    }

    if isinstance(diag_cog, dict):
        # Caso A: bloque ya agrupado por estado (`microhabilidades_por_estado` o `por_estado`).
        agrupado = diag_cog.get("microhabilidades_por_estado") or diag_cog.get("por_estado")
        if isinstance(agrupado, dict):
            for est_clave in ESTADOS_MICROHABILIDAD:
                items = agrupado.get(est_clave)
                if isinstance(items, list):
                    for item in items:
                        if isinstance(item, dict):
                            nombre = (
                                item.get("microhabilidad")
                                or item.get("descripcion")
                                or item.get("nombre")
                                or item.get("habilidad")
                                or item.get("id")
                            )
                            fam_nom = (
                                item.get("familia_nombre")
                                or nombres_familia_por_id.get(item.get("familia_id"))
                                or item.get("familia")
                                or item.get("familia_id")
                            )
                            _registrar(nombre, item.get("estado") or est_clave, item.get("oa"), fam_nom)
                            fuente_cognitiva_usada = True
                        elif isinstance(item, str):
                            _registrar(item, est_clave)
                            fuente_cognitiva_usada = True

        # Caso B: lista o diccionario plano en `microhabilidades` (compatible con `diagnostico_cognitivo.py`).
        micros = diag_cog.get("microhabilidades")
        if isinstance(micros, list):
            for item in micros:
                if isinstance(item, dict):
                    nombre = (
                        item.get("microhabilidad")
                        or item.get("descripcion")
                        or item.get("nombre")
                        or item.get("habilidad")
                        or item.get("id")
                    )
                    fam_nom = (
                        item.get("familia_nombre")
                        or nombres_familia_por_id.get(item.get("familia_id"))
                        or item.get("familia")
                        or item.get("familia_id")
                    )
                    _registrar(nombre, item.get("estado"), item.get("oa"), fam_nom)
                    fuente_cognitiva_usada = True
        elif isinstance(micros, dict):
            for micro_id, detalle in micros.items():
                if isinstance(detalle, dict):
                    nombre = (
                        detalle.get("descripcion")
                        or detalle.get("nombre")
                        or detalle.get("microhabilidad")
                        or micro_id
                    )
                    fam_nom = (
                        detalle.get("familia_nombre")
                        or nombres_familia_por_id.get(detalle.get("familia_id"))
                        or detalle.get("familia")
                        or detalle.get("familia_id")
                    )
                    _registrar(nombre, detalle.get("estado"), detalle.get("oa"), fam_nom)
                    fuente_cognitiva_usada = True
                elif isinstance(detalle, str):
                    _registrar(micro_id, detalle)
                    fuente_cognitiva_usada = True

    # Respaldo compatible con la salida actual de `construir_resultado`.
    if not fuente_cognitiva_usada:
        nivel_contenido = resultado.get("nivel_por_contenido") or []
        for contenido in nivel_contenido:
            oa_cod = contenido.get("codigo") or contenido.get("oa")
            familia = contenido.get("familia_nombre")
            estado = contenido.get("estado")
            subhabs = contenido.get("subhabilidades_evaluables") or []
            for subhab in subhabs:
                _registrar(subhab, estado, oa_cod, familia)

        if not por_clave:
            for hab_item in resultado.get("nivel_por_habilidad") or []:
                _registrar(
                    hab_item.get("habilidad"),
                    hab_item.get("estado"),
                    hab_item.get("oa"),
                    hab_item.get("familia_nombre"),
                )

        if not por_clave:
            for oa_item in resultado.get("oas_evaluados") or []:
                _registrar(
                    oa_item.get("habilidad") or oa_item.get("oa"),
                    oa_item.get("estado"),
                    oa_item.get("oa"),
                    oa_item.get("familia_nombre"),
                )

    listas: dict[str, list[dict]] = {est: [] for est in ESTADOS_MICROHABILIDAD}
    for registro in por_clave.values():
        listas[registro["estado"]].append(registro)

    for est in ESTADOS_MICROHABILIDAD:
        listas[est].sort(key=lambda x: ((x["familia_nombre"] or ""), (x["oa"] or ""), x["microhabilidad"]))

    resumen = {est: len(listas[est]) for est in ESTADOS_MICROHABILIDAD}
    resumen["total"] = sum(resumen.values())

    return {
        "resumen": resumen,
        "logrado": listas["logrado"],
        "en_desarrollo": listas["en_desarrollo"],
        "requiere_reforzamiento": listas["requiere_reforzamiento"],
        "evidencia_insuficiente": listas["evidencia_insuficiente"],
        "no_evaluado": listas["no_evaluado"],
    }


def _extraer_posibles_errores_conceptuales(resultado: dict) -> list[str]:
    """Recopila y deduplica dificultades e hipótesis de error conceptual."""
    errores: list[str] = []

    diag_cog = resultado.get("diagnostico_cognitivo")
    if isinstance(diag_cog, dict):
        for clave in (
            "hipotesis_errores_conceptuales",
            "posibles_errores_conceptuales",
            "hipotesis_error",
            "errores_conceptuales",
            "errores_detectados",
        ):
            items = diag_cog.get(clave)
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict):
                        texto = (
                            item.get("descripcion")
                            or item.get("hipotesis")
                            or item.get("dificultad_matematica")
                            or item.get("tipo_error")
                            or item.get("error")
                        )
                        _agregar_unico(errores, texto)
                    elif isinstance(item, str):
                        _agregar_unico(errores, item)

    for ev in resultado.get("evidencias") or []:
        if ev.get("es_correcta"):
            continue
        if _es_omision_o_no_se(ev):
            continue
        _agregar_unico(errores, ev.get("dificultad_matematica"))
        if not ev.get("dificultad_matematica"):
            tipo_err = ev.get("tipo_error")
            if tipo_err and str(tipo_err).strip().lower() not in {"error_general", "sin_error"}:
                _agregar_unico(errores, tipo_err)

    for cont in resultado.get("nivel_por_contenido") or []:
        _agregar_unico(errores, cont.get("dificultad_detectada"))

    for ruta in resultado.get("rutas_reforzamiento_sugeridas") or []:
        _agregar_unico(errores, ruta.get("dificultad_detectada"))

    return errores


def _construir_rutas_personalizadas(
    resultado: dict,
    oas_por_codigo: dict[str, dict],
) -> list[dict]:
    """Ordena pasos de reforzamiento desde el prerrequisito más basal hasta el OA de entrada."""
    descensos = resultado.get("descensos_detectados") or []
    rutas_sugeridas = resultado.get("rutas_reforzamiento_sugeridas") or []
    rutas_por_oa = {r["oa"]: r for r in rutas_sugeridas if isinstance(r, dict) and r.get("oa")}
    punto_partida = resultado.get("punto_partida_sugerido")

    # Construimos cadenas de descenso: desde_oa -> hacia_oa.
    hijos_por_padre: dict[str, list[str]] = defaultdict(list)
    hijos_set: set[str] = set()
    for desc in descensos:
        origen = desc.get("desde_oa")
        destino = desc.get("hacia_oa")
        if origen and destino:
            if destino not in hijos_por_padre[origen]:
                hijos_por_padre[origen].append(destino)
            hijos_set.add(destino)

    raices_descenso = [oa for oa in hijos_por_padre if oa not in hijos_set]
    rutas_ordenadas: list[dict] = []
    oas_en_rutas: set[str] = set()

    def _crear_paso(oa_cod: str, orden: int, rol: str) -> dict:
        info_oa = oas_por_codigo.get(oa_cod, {})
        info_ruta = rutas_por_oa.get(oa_cod, {})
        curso_oa = info_oa.get("curso_oa") or info_ruta.get("curso_oa")
        familia = info_oa.get("familia_nombre") or info_ruta.get("familia_nombre") or "Matemática"
        estado_oa = info_oa.get("estado") or info_ruta.get("estado") or "requiere_apoyo"
        dificultad = info_ruta.get("dificultad_detectada")
        habs_ingreso = list(info_ruta.get("habilidades_fundamentales_ingreso") or [])
        ejercicios = list(info_ruta.get("ejercicios_reforzamiento") or [])

        if rol == "prerrequisito_basal":
            objetivo = f"Consolidar base fundacional en {oa_cod} antes de escalar al objetivo del curso."
        elif rol == "oa_objetivo_entrada":
            objetivo = f"Verificar transferencia y dominio en el objetivo de entrada {oa_cod}."
        else:
            objetivo = f"Reforzar escalón intermedio {oa_cod} como puente hacia el objetivo del curso."

        return {
            "orden": orden,
            "oa": oa_cod,
            "curso_oa": curso_oa,
            "familia_nombre": familia,
            "rol_en_ruta": rol,
            "estado_actual": estado_oa,
            "dificultad_detectada": dificultad,
            "habilidades_fundamentales_ingreso": habs_ingreso,
            "ejercicios_reforzamiento": ejercicios,
            "objetivo_paso": objetivo,
        }

    # 1. Cadenas originadas en descensos: las recorremos de entrada -> basal y luego invertimos.
    for raiz in raices_descenso:
        cadena_descenso: list[str] = [raiz]
        visitados = {raiz}
        actual = raiz
        while hijos_por_padre.get(actual):
            siguiente = next((h for h in hijos_por_padre[actual] if h not in visitados), None)
            if siguiente is None:
                break
            cadena_descenso.append(siguiente)
            visitados.add(siguiente)
            actual = siguiente

        cadena_ascendente = list(reversed(cadena_descenso))
        pasos: list[dict] = []
        total = len(cadena_ascendente)
        for idx, oa_cod in enumerate(cadena_ascendente, start=1):
            if idx == 1:
                rol = "prerrequisito_basal"
            elif idx == total:
                rol = "oa_objetivo_entrada"
            else:
                rol = "prerrequisito_intermedio"
            pasos.append(_crear_paso(oa_cod, idx, rol))
            oas_en_rutas.add(oa_cod)

        familia_ruta = pasos[0]["familia_nombre"] if pasos else "Matemática"
        rutas_ordenadas.append(
            {
                "familia_nombre": familia_ruta,
                "oa_objetivo_entrada": raiz,
                "oa_inicio_sugerido": cadena_ascendente[0],
                "pasos": pasos,
            }
        )

    # 2. Brechas sin descenso registrado (por ejemplo OA fundacionales o en verificación).
    pendientes_sin_descenso = [
        r for r in rutas_sugeridas if isinstance(r, dict) and r.get("oa") and r["oa"] not in oas_en_rutas
    ]
    pendientes_sin_descenso.sort(key=lambda r: (r.get("curso_oa") or 99, r.get("oa") or ""))

    for ruta in pendientes_sin_descenso:
        oa_cod = ruta["oa"]
        paso = _crear_paso(oa_cod, 1, "oa_objetivo_entrada")
        oas_en_rutas.add(oa_cod)
        rutas_ordenadas.append(
            {
                "familia_nombre": paso["familia_nombre"],
                "oa_objetivo_entrada": oa_cod,
                "oa_inicio_sugerido": oa_cod,
                "pasos": [paso],
            }
        )

    # 3. Respaldo si existe `punto_partida_sugerido` no cubierto aún.
    if isinstance(punto_partida, dict) and punto_partida.get("oa") and punto_partida["oa"] not in oas_en_rutas:
        oa_cod = punto_partida["oa"]
        paso = {
            "orden": 1,
            "oa": oa_cod,
            "curso_oa": punto_partida.get("curso_oa"),
            "familia_nombre": punto_partida.get("familia_nombre") or "Matemática",
            "rol_en_ruta": "prerrequisito_basal",
            "estado_actual": "requiere_apoyo",
            "dificultad_detectada": punto_partida.get("motivo"),
            "habilidades_fundamentales_ingreso": list(
                punto_partida.get("habilidades_fundamentales_ingreso") or []
            ),
            "ejercicios_reforzamiento": list(punto_partida.get("ejercicios_reforzamiento") or []),
            "objetivo_paso": f"Iniciar reforzamiento focalizado en {oa_cod}.",
        }
        rutas_ordenadas.insert(
            0,
            {
                "familia_nombre": paso["familia_nombre"],
                "oa_objetivo_entrada": oa_cod,
                "oa_inicio_sugerido": oa_cod,
                "pasos": [paso],
            },
        )

    return rutas_ordenadas


def _generar_recomendaciones_individuales(
    resultado: dict,
    fortalezas: list[dict],
    brechas: list[dict],
    prerrequisitos: list[dict],
    errores: list[str],
    micros_por_estado: dict,
) -> list[str]:
    """Construye entre 3 y 5 recomendaciones pedagógicas concretas para el docente."""
    recomendaciones: list[str] = []
    evidencias = resultado.get("evidencias") or []
    total_omisiones = sum(1 for ev in evidencias if _es_omision_o_no_se(ev))
    diag_cog = resultado.get("diagnostico_cognitivo")
    if isinstance(diag_cog, dict) and isinstance(diag_cog.get("conteo_respuestas"), dict):
        conteo = diag_cog["conteo_respuestas"]
        total_omisiones = max(
            total_omisiones,
            int(conteo.get("omisiones", 0)) + int(conteo.get("no_se", 0)),
        )
    punto_partida = resultado.get("punto_partida_sugerido")

    # 1. Inicio de reforzamiento o profundización según brechas detectadas.
    if isinstance(punto_partida, dict) and punto_partida.get("oa"):
        oa_base = punto_partida["oa"]
        familia_base = punto_partida.get("familia_nombre") or "el campo evaluado"
        recomendaciones.append(
            f"Iniciar el apoyo focalizado en {oa_base} ({familia_base}) con práctica guiada "
            "breve antes de retomar los objetivos de entrada, manteniendo al estudiante en su curso."
        )
    elif prerrequisitos:
        pr = prerrequisitos[0]
        recomendaciones.append(
            f"Nivelar primero el prerrequisito {pr['oa']} ({pr.get('familia_nombre') or 'Matemática'}) "
            "mediante modelamiento paso a paso y verificación de comprensión."
        )
    elif brechas:
        primera = brechas[0]
        recomendaciones.append(
            f"Planificar sesiones cortas de acompañamiento en {primera.get('familia_nombre') or 'el área con brecha'} "
            f"({primera.get('oa') or primera.get('microhabilidad')}) con retroalimentación inmediata."
        )
    elif fortalezas:
        recomendaciones.append(
            "Proponer desafíos de profundización, resolución de problemas abiertos y transferencia "
            "a contextos nuevos en las familias matemáticas consolidadas."
        )

    # 2. Abordaje de errores conceptuales específicos.
    if errores:
        muestra_error = errores[0]
        recomendaciones.append(
            f"Abordar explícitamente la posible dificultad conceptual detectada ('{muestra_error}') "
            "usando representaciones concretas/pictóricas y análisis guiado del error."
        )

    # 3. Manejo de omisiones, 'no sé' o evidencia insuficiente.
    evidencia_insuf = micros_por_estado["resumen"].get("evidencia_insuficiente", 0)
    if total_omisiones > 0:
        recomendaciones.append(
            "Realizar una verificación breve sin presión evaluativa (oral o con material concreto) "
            "en los ítems omitidos o con respuesta 'no sé' para distinguir falta de exposición de brecha conceptual."
        )
    elif evidencia_insuf > 0:
        recomendaciones.append(
            "Complementar con una breve actividad formativa las microhabilidades con evidencia insuficiente "
            "(evaluadas en una sola oportunidad) para confirmar su nivel de consolidación."
        )

    # 4. Consolidación de aprendizajes en desarrollo.
    if micros_por_estado["resumen"].get("en_desarrollo", 0) > 0:
        recomendaciones.append(
            "Incorporar tickets de salida y ejercicios guiados en las microhabilidades en desarrollo "
            "para confirmar estabilidad antes de avanzar a contenidos más complejos."
        )

    # 5. Aprovechamiento de fortalezas como andamiaje.
    if fortalezas:
        recomendaciones.append(
            "Utilizar las fortalezas matemáticas consolidadas como punto de apoyo y motivación "
            "en actividades mixtas o trabajo entre pares."
        )

    # Garantizamos estrictamente entre 3 y 5 recomendaciones concretas.
    respaldos = [
        "Monitorear el progreso con evaluaciones formativas breves cada dos semanas para ajustar los apoyos.",
        "Fomentar que el estudiante explique en voz alta su procedimiento para fortalecer la metacognición matemática.",
        "Integrar problemas contextualizados cotidianos que conecten las distintas familias matemáticas del curso.",
    ]
    for respaldo in respaldos:
        if len(recomendaciones) >= 3:
            break
        _agregar_unico(recomendaciones, respaldo)

    return recomendaciones[:5]


def construir_informe_individual(resultado: dict) -> dict:
    """Construye el informe pedagógico individual a partir de un resultado de SIGRA 2.0.

    Compatible tanto con la salida estándar de `MotorDiagnosticoAdaptativo.construir_resultado`
    como con resultados enriquecidos con el bloque opcional `diagnostico_cognitivo`.
    """
    resultado = resultado or {}
    curso_evaluado = resultado.get("curso_evaluado")
    oas_evaluados = resultado.get("oas_evaluados") or []
    oas_por_codigo = {item["oa"]: item for item in oas_evaluados if isinstance(item, dict) and item.get("oa")}
    nivel_por_familia = resultado.get("nivel_por_familia") or []
    nivel_por_contenido = resultado.get("nivel_por_contenido") or []
    contenido_por_oa = {
        c.get("codigo") or c.get("oa"): c
        for c in nivel_por_contenido
        if isinstance(c, dict) and (c.get("codigo") or c.get("oa"))
    }
    aprendizajes_apoyo = (
        resultado.get("aprendizajes_requieren_apoyo")
        or resultado.get("aprendizajes_con_apoyo")
        or []
    )

    micros_por_estado = _extraer_microhabilidades_por_estado(resultado)
    posibles_errores = _extraer_posibles_errores_conceptuales(resultado)

    # 1. Fortalezas matemáticas (familias consolidadas, OA logrados y microhabilidades logradas).
    fortalezas_matematicas: list[dict] = []
    for fam in nivel_por_familia:
        if fam.get("estado") == "consolidado":
            fortalezas_matematicas.append(
                {
                    "tipo": "familia_consolidada",
                    "referencia": fam.get("familia_nombre") or fam.get("familia_id"),
                    "nivel_alcanzado": fam.get("nivel_alcanzado"),
                    "descripcion": (
                        f"Familia consolidada: {fam.get('familia_nombre')} "
                        f"({fam.get('nivel_alcanzado_etiqueta') or 'consolidado'})."
                    ),
                }
            )

    for oa_item in oas_evaluados:
        if oa_item.get("estado") in ESTADOS_OA_CONSOLIDADOS:
            fortalezas_matematicas.append(
                {
                    "tipo": "oa_logrado",
                    "referencia": oa_item.get("oa"),
                    "familia_nombre": oa_item.get("familia_nombre"),
                    "curso_oa": oa_item.get("curso_oa"),
                    "descripcion": (
                        f"OA logrado: {oa_item.get('oa')} ({oa_item.get('habilidad') or oa_item.get('familia_nombre')})."
                    ),
                }
            )

    for micro in micros_por_estado["logrado"]:
        fortalezas_matematicas.append(
            {
                "tipo": "microhabilidad_lograda",
                "referencia": micro["microhabilidad"],
                "oa": micro.get("oa"),
                "familia_nombre": micro.get("familia_nombre"),
                "descripcion": f"Microhabilidad lograda: {micro['microhabilidad']}.",
            }
        )

    # 2. Brechas de aprendizaje (OA y microhabilidades con dificultad).
    brechas_aprendizaje: list[dict] = []
    oas_brecha_vistos: set[str] = set()

    fuente_oas_brecha = list(aprendizajes_apoyo)
    for oa_item in oas_evaluados:
        if oa_item.get("estado") in ESTADOS_OA_CON_BRECHA and oa_item.get("oa") not in {
            x.get("oa") for x in fuente_oas_brecha
        }:
            fuente_oas_brecha.append(oa_item)

    for item in fuente_oas_brecha:
        oa_cod = item.get("oa")
        if not oa_cod or oa_cod in oas_brecha_vistos:
            continue
        oas_brecha_vistos.add(oa_cod)
        detalle_cont = contenido_por_oa.get(oa_cod, {})
        brechas_aprendizaje.append(
            {
                "tipo": "oa",
                "oa": oa_cod,
                "curso_oa": item.get("curso_oa") or detalle_cont.get("curso_contenido"),
                "familia_id": item.get("familia_principal") or detalle_cont.get("familia_principal"),
                "familia_nombre": item.get("familia_nombre") or detalle_cont.get("familia_nombre"),
                "subcampo": item.get("subcampo") or detalle_cont.get("subcampo"),
                "habilidad": item.get("habilidad"),
                "estado": item.get("estado"),
                "dificultad_detectada": detalle_cont.get("dificultad_detectada"),
            }
        )

    for estado_brecha in ("requiere_reforzamiento", "en_desarrollo"):
        for micro in micros_por_estado[estado_brecha]:
            brechas_aprendizaje.append(
                {
                    "tipo": "microhabilidad",
                    "microhabilidad": micro["microhabilidad"],
                    "oa": micro.get("oa"),
                    "familia_nombre": micro.get("familia_nombre"),
                    "estado": micro["estado"],
                }
            )

    # 3. Prerrequisitos pendientes detectados durante descensos.
    prerrequisitos_pendientes: list[dict] = []
    prereqs_vistos: set[str] = set()

    for desc in resultado.get("descensos_detectados") or []:
        hacia_oa = desc.get("hacia_oa")
        if not hacia_oa or hacia_oa in prereqs_vistos:
            continue
        info_oa = oas_por_codigo.get(hacia_oa, {})
        estado_oa = info_oa.get("estado", "requiere_apoyo")
        if estado_oa not in ESTADOS_OA_CONSOLIDADOS:
            prereqs_vistos.add(hacia_oa)
            prerrequisitos_pendientes.append(
                {
                    "oa": hacia_oa,
                    "curso_oa": desc.get("hacia_curso") or info_oa.get("curso_oa"),
                    "desde_oa": desc.get("desde_oa"),
                    "desde_curso": desc.get("desde_curso"),
                    "familia_nombre": info_oa.get("familia_nombre"),
                    "estado": estado_oa,
                    "motivo": desc.get("motivo"),
                }
            )

    # También incluimos OA de cursos inferiores evaluados con brecha aunque no hubiera descenso explícito.
    if isinstance(curso_evaluado, int):
        for oa_item in oas_evaluados:
            oa_cod = oa_item.get("oa")
            curso_oa = oa_item.get("curso_oa")
            if (
                oa_cod
                and oa_cod not in prereqs_vistos
                and isinstance(curso_oa, int)
                and curso_oa < curso_evaluado
                and oa_item.get("estado") not in ESTADOS_OA_CONSOLIDADOS
            ):
                prereqs_vistos.add(oa_cod)
                prerrequisitos_pendientes.append(
                    {
                        "oa": oa_cod,
                        "curso_oa": curso_oa,
                        "desde_oa": None,
                        "desde_curso": curso_evaluado,
                        "familia_nombre": oa_item.get("familia_nombre"),
                        "estado": oa_item.get("estado"),
                        "motivo": "OA de curso previo no consolidado durante la evaluación.",
                    }
                )

    prerrequisitos_pendientes.sort(key=lambda x: (x.get("curso_oa") or 99, x.get("oa") or ""))

    # 4. Nivel referencial por familia matemática (sin degradación global de curso).
    familias_enriquecidas: list[dict] = []
    for fam in nivel_por_familia:
        copia = dict(fam)
        copia["referencial_solo_familia"] = True
        copia["curso_estudiante_vigente"] = curso_evaluado
        familias_enriquecidas.append(copia)

    nivel_referencial_por_familia = {
        "curso_evaluado": curso_evaluado,
        "clasificacion_global_curso_inferior": False,
        "criterio_no_degradacion_global": CRITERIO_NO_DEGRADACION_GLOBAL,
        "familias": familias_enriquecidas,
    }

    # 5. Rutas personalizadas de reforzamiento y recomendaciones docentes.
    rutas_personalizadas = _construir_rutas_personalizadas(resultado, oas_por_codigo)
    recomendaciones_docentes = _generar_recomendaciones_individuales(
        resultado=resultado,
        fortalezas=fortalezas_matematicas,
        brechas=brechas_aprendizaje,
        prerrequisitos=prerrequisitos_pendientes,
        errores=posibles_errores,
        micros_por_estado=micros_por_estado,
    )

    return {
        "curso_evaluado": curso_evaluado,
        "estado_diagnostico": resultado.get("estado_diagnostico", "sin_datos"),
        "clasificacion_global_curso_inferior": False,
        "criterio_no_degradacion_global": CRITERIO_NO_DEGRADACION_GLOBAL,
        "fortalezas_matematicas": fortalezas_matematicas,
        "microhabilidades_por_estado": micros_por_estado,
        "brechas_aprendizaje": brechas_aprendizaje,
        "prerrequisitos_pendientes": prerrequisitos_pendientes,
        "posibles_errores_conceptuales": posibles_errores,
        "nivel_referencial_por_familia": nivel_referencial_por_familia,
        "rutas_personalizadas_reforzamiento": rutas_personalizadas,
        "recomendaciones_docentes": recomendaciones_docentes,
    }


def _clasificar_estado_familia_grupal(estado: str | None) -> str:
    """Agrupa los estados de una familia en las categorías del resumen de curso."""
    clave = str(estado or "").strip().lower()
    if clave == "consolidado":
        return "consolidado"
    if clave in {"requiere_verificacion", "en_progreso_con_brechas", "en_desarrollo"}:
        return "en_verificacion"
    if clave == "requiere_apoyo":
        return "requiere_apoyo"
    return "en_verificacion"


def construir_informe_grupal(curso: int, sesiones_anonimas: list[dict]) -> dict:
    """Construye el informe pedagógico grupal de un curso usando solo etiquetas anónimas.

    Cada elemento de `sesiones_anonimas` debe tener la forma:
    `{"etiqueta_anonima": "Estudiante 1", "resultado": {...}}`.
    Si falta `etiqueta_anonima`, se asigna automáticamente `"Estudiante 1"`, `"Estudiante 2"`, etc.
    """
    sesiones = sesiones_anonimas or []
    total_estudiantes = len(sesiones)

    # Estructuras de acumulación grupal.
    familias_acum: dict[str, dict] = {}
    brechas_oa_estudiantes: dict[str, set[str]] = defaultdict(set)
    brechas_oa_meta: dict[str, dict] = {}
    brechas_micro_estudiantes: dict[str, set[str]] = defaultdict(set)
    brechas_micro_meta: dict[str, dict] = {}
    errores_estudiantes: dict[str, set[str]] = defaultdict(set)
    errores_texto_original: dict[str, str] = {}

    apoyo_por_familia: dict[str, dict] = {}
    estudiantes_verificacion: list[str] = []
    estudiantes_profundizacion: list[str] = []

    for indice, entrada in enumerate(sesiones, start=1):
        entrada = entrada or {}
        etiqueta = str(entrada.get("etiqueta_anonima") or "").strip() or f"Estudiante {indice}"
        resultado = entrada.get("resultado") if isinstance(entrada.get("resultado"), dict) else {}
        informe_ind = construir_informe_individual(resultado)

        familias_ind = informe_ind["nivel_referencial_por_familia"]["familias"]
        tiene_apoyo_familia = False
        tiene_verificacion_o_desarrollo = False
        todas_consolidadas = bool(familias_ind)

        for fam in familias_ind:
            fam_id = fam.get("familia_id") or fam.get("familia_nombre") or "general"
            fam_nombre = fam.get("familia_nombre") or fam_id
            categoria = _clasificar_estado_familia_grupal(fam.get("estado"))

            acum = familias_acum.setdefault(
                fam_id,
                {
                    "familia_id": fam_id,
                    "familia_nombre": fam_nombre,
                    "total_evaluados": 0,
                    "consolidado": 0,
                    "en_verificacion": 0,
                    "requiere_apoyo": 0,
                },
            )
            acum["total_evaluados"] += 1
            acum[categoria] += 1

            if categoria != "consolidado":
                todas_consolidadas = False

            if fam.get("estado") in {"requiere_apoyo", "en_progreso_con_brechas"}:
                tiene_apoyo_familia = True
                grupo_fam = apoyo_por_familia.setdefault(
                    fam_id,
                    {
                        "familia_id": fam_id,
                        "familia_nombre": fam_nombre,
                        "estudiantes": [],
                        "oas_foco": Counter(),
                        "subcampos": set(),
                    },
                )
                if etiqueta not in grupo_fam["estudiantes"]:
                    grupo_fam["estudiantes"].append(etiqueta)
                for oa_b in fam.get("oas_con_brecha") or []:
                    grupo_fam["oas_foco"][oa_b] += 1
                for subc in fam.get("subcampos_evaluados") or []:
                    grupo_fam["subcampos"].add(subc)
            elif categoria == "en_verificacion":
                tiene_verificacion_o_desarrollo = True

        # Acumulamos brechas comunes (OA y microhabilidades).
        for brecha in informe_ind["brechas_aprendizaje"]:
            if brecha.get("tipo") == "oa" and brecha.get("oa"):
                oa_cod = brecha["oa"]
                brechas_oa_estudiantes[oa_cod].add(etiqueta)
                brechas_oa_meta.setdefault(
                    oa_cod,
                    {
                        "familia_nombre": brecha.get("familia_nombre"),
                        "curso_oa": brecha.get("curso_oa"),
                        "habilidad": brecha.get("habilidad"),
                    },
                )
            elif brecha.get("tipo") == "microhabilidad" and brecha.get("microhabilidad"):
                micro_nom = brecha["microhabilidad"]
                clave_m = micro_nom.lower()
                brechas_micro_estudiantes[clave_m].add(etiqueta)
                brechas_micro_meta.setdefault(
                    clave_m,
                    {
                        "microhabilidad": micro_nom,
                        "familia_nombre": brecha.get("familia_nombre"),
                        "oa": brecha.get("oa"),
                    },
                )

        # Acumulamos posibles errores conceptuales frecuentes.
        for err in informe_ind["posibles_errores_conceptuales"]:
            clave_e = err.lower()
            errores_estudiantes[clave_e].add(etiqueta)
            errores_texto_original.setdefault(clave_e, err)

        # Clasificación para grupos complementarios (verificación guiada / profundización).
        resumen_micros = informe_ind["microhabilidades_por_estado"]["resumen"]
        if (
            tiene_verificacion_o_desarrollo
            or resumen_micros.get("en_desarrollo", 0) > 0
            or resumen_micros.get("evidencia_insuficiente", 0) > 0
        ):
            estudiantes_verificacion.append(etiqueta)

        if todas_consolidadas and not informe_ind["brechas_aprendizaje"] and not tiene_apoyo_familia:
            estudiantes_profundizacion.append(etiqueta)

    # 1. Resumen por familia matemática.
    resumen_por_familia: list[dict] = []
    for fam_id in sorted(familias_acum.keys(), key=lambda fid: familias_acum[fid]["familia_nombre"]):
        datos = dict(familias_acum[fam_id])
        total_fam = datos["total_evaluados"]
        datos["porcentaje_consolidado"] = (
            round(100.0 * datos["consolidado"] / total_fam, 1) if total_fam else 0.0
        )
        resumen_por_familia.append(datos)

    # 2. Brechas comunes ordenadas por frecuencia.
    brechas_comunes: list[dict] = []
    for oa_cod, ests in brechas_oa_estudiantes.items():
        meta = brechas_oa_meta.get(oa_cod, {})
        frec = len(ests)
        brechas_comunes.append(
            {
                "tipo": "oa",
                "identificador": oa_cod,
                "familia_nombre": meta.get("familia_nombre"),
                "curso_oa": meta.get("curso_oa"),
                "descripcion": meta.get("habilidad") or oa_cod,
                "frecuencia": frec,
                "porcentaje_curso": round(100.0 * frec / total_estudiantes, 1) if total_estudiantes else 0.0,
                "estudiantes_anonimos": sorted(ests),
            }
        )

    for clave_m, ests in brechas_micro_estudiantes.items():
        meta = brechas_micro_meta.get(clave_m, {})
        frec = len(ests)
        brechas_comunes.append(
            {
                "tipo": "microhabilidad",
                "identificador": meta.get("microhabilidad") or clave_m,
                "familia_nombre": meta.get("familia_nombre"),
                "oa": meta.get("oa"),
                "descripcion": meta.get("microhabilidad") or clave_m,
                "frecuencia": frec,
                "porcentaje_curso": round(100.0 * frec / total_estudiantes, 1) if total_estudiantes else 0.0,
                "estudiantes_anonimos": sorted(ests),
            }
        )

    brechas_comunes.sort(key=lambda x: (-x["frecuencia"], x["tipo"], x["identificador"]))

    # 3. Posibles errores conceptuales frecuentes en el grupo.
    posibles_errores_frecuentes_grupo: list[dict] = []
    for clave_e, ests in errores_estudiantes.items():
        frec = len(ests)
        posibles_errores_frecuentes_grupo.append(
            {
                "error_conceptual": errores_texto_original[clave_e],
                "frecuencia": frec,
                "porcentaje_curso": round(100.0 * frec / total_estudiantes, 1) if total_estudiantes else 0.0,
                "estudiantes_anonimos": sorted(ests),
            }
        )
    posibles_errores_frecuentes_grupo.sort(key=lambda x: (-x["frecuencia"], x["error_conceptual"]))

    # 4. Agrupamientos flexibles por necesidad de aprendizaje (sin etiquetar por curso inferior).
    agrupamientos_flexibles: list[dict] = []
    for fam_id in sorted(apoyo_por_familia.keys(), key=lambda fid: apoyo_por_familia[fid]["familia_nombre"]):
        g = apoyo_por_familia[fam_id]
        oas_foco = [oa for oa, _ in g["oas_foco"].most_common(3)]
        subcampos = sorted(g["subcampos"])
        foco_texto = ", ".join(oas_foco) if oas_foco else g["familia_nombre"]
        agrupamientos_flexibles.append(
            {
                "nombre_grupo": f"Apoyo focalizado: {g['familia_nombre']}",
                "tipo_agrupamiento": "apoyo_focalizado",
                "familia_id": g["familia_id"],
                "familia_nombre": g["familia_nombre"],
                "subcampos_foco": subcampos,
                "oas_foco": oas_foco,
                "estudiantes": list(g["estudiantes"]),
                "cantidad_estudiantes": len(g["estudiantes"]),
                "objetivo_pedagogico": (
                    f"Nivelar prerrequisitos y consolidar aprendizajes clave en {g['familia_nombre']} "
                    f"(foco: {foco_texto})."
                ),
                "actividad_sugerida": (
                    f"Taller guiado de 20 minutos en {g['familia_nombre']} con material concreto/visual, "
                    "modelamiento docente y práctica graduada por parejas."
                ),
                "criterio_flexibilidad": (
                    "Agrupamiento temporal y específico por campo matemático; "
                    "no implica reasignación a un curso inferior."
                ),
            }
        )

    if estudiantes_verificacion:
        agrupamientos_flexibles.append(
            {
                "nombre_grupo": "Consolidación y verificación guiada",
                "tipo_agrupamiento": "consolidacion_verificacion",
                "familia_id": None,
                "familia_nombre": "Transversal",
                "subcampos_foco": [],
                "oas_foco": [],
                "estudiantes": list(estudiantes_verificacion),
                "cantidad_estudiantes": len(estudiantes_verificacion),
                "objetivo_pedagogico": (
                    "Estabilizar aprendizajes en desarrollo y confirmar dominio en ítems con evidencia mixta."
                ),
                "actividad_sugerida": (
                    "Estación de práctica semi-autónoma con tarjetas autocorregibles y chequeo docente breve."
                ),
                "criterio_flexibilidad": (
                    "Grupo rotativo: los estudiantes migran a profundización al confirmar consolidación."
                ),
            }
        )

    if estudiantes_profundizacion:
        agrupamientos_flexibles.append(
            {
                "nombre_grupo": "Profundización y desafíos matemáticos",
                "tipo_agrupamiento": "profundizacion",
                "familia_id": None,
                "familia_nombre": "Transversal",
                "subcampos_foco": [],
                "oas_foco": [],
                "estudiantes": list(estudiantes_profundizacion),
                "cantidad_estudiantes": len(estudiantes_profundizacion),
                "objetivo_pedagogico": (
                    "Ampliar el razonamiento matemático mediante resolución de problemas no rutinarios."
                ),
                "actividad_sugerida": (
                    "Desafíos de aplicación abierta, formulación de estrategias múltiples y argumentación entre pares."
                ),
                "criterio_flexibilidad": (
                    "Grupo dinámico compatible con participación en talleres específicos si surge una nueva necesidad."
                ),
            }
        )

    # 5. Recomendaciones docentes de inicio de año para el curso.
    recomendaciones_curso: list[str] = []
    if resumen_por_familia:
        familia_prioritaria = max(
            resumen_por_familia,
            key=lambda f: (f["requiere_apoyo"], f["en_verificacion"], -f["consolidado"]),
        )
        if familia_prioritaria["requiere_apoyo"] > 0:
            recomendaciones_curso.append(
                f"Priorizar las primeras semanas en {familia_prioritaria['familia_nombre']}, "
                f"donde {familia_prioritaria['requiere_apoyo']} de {familia_prioritaria['total_evaluados']} "
                "estudiantes requieren apoyo focalizado."
            )

    if brechas_comunes:
        top_brecha = brechas_comunes[0]
        recomendaciones_curso.append(
            f"Dedicar cápsulas de nivelación grupal a {top_brecha['identificador']} "
            f"({top_brecha['frecuencia']} estudiante(s) con dificultad)."
        )

    if posibles_errores_frecuentes_grupo:
        top_err = posibles_errores_frecuentes_grupo[0]
        recomendaciones_curso.append(
            f"Realizar una puesta en común de errores típicos en torno a '{top_err['error_conceptual']}' "
            "para fortalecer la comprensión conceptual del curso."
        )

    if agrupamientos_flexibles:
        recomendaciones_curso.append(
            "Organizar el aula mediante estaciones y agrupamientos flexibles por campo matemático, "
            "revisando los grupos cada dos semanas sin etiquetar a ningún estudiante en un curso inferior."
        )

    respaldos_curso = [
        "Implementar evaluaciones formativas breves (tickets de salida) para monitorear el cierre de brechas.",
        "Combinar trabajo guiado en grupos pequeños con desafíos abiertos para mantener el compromiso de todo el curso.",
        "Mantener el registro de seguimiento del curso con códigos anónimos en las instancias de análisis pedagógico.",
    ]
    for respaldo in respaldos_curso:
        if len(recomendaciones_curso) >= 3:
            break
        _agregar_unico(recomendaciones_curso, respaldo)

    return {
        "curso": int(curso),
        "total_estudiantes": total_estudiantes,
        "clasificacion_global_curso_inferior": False,
        "criterio_no_degradacion_global": CRITERIO_NO_DEGRADACION_GLOBAL,
        "resumen_por_familia": resumen_por_familia,
        "brechas_comunes": brechas_comunes,
        "posibles_errores_frecuentes_grupo": posibles_errores_frecuentes_grupo,
        "agrupamientos_flexibles": agrupamientos_flexibles,
        "recomendaciones_docentes_curso": recomendaciones_curso[:5],
        "nota_privacidad": NOTA_PRIVACIDAD_GRUPAL,
    }
