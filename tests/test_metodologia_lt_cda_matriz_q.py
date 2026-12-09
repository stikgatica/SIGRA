"""Pruebas integrales de metodología LT + CDA + Matriz Q + Informes en SIGRA 2.0.

Usa exclusivamente `cliente_api` y `cliente_interfaz` (`ClienteASGI` en `tests/conftest.py`).
"""

import json
import re
from pathlib import Path

from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.diagnostico_cognitivo import (
    ESTADO_EN_DESARROLLO,
    ESTADO_EVIDENCIA_INSUFICIENTE,
    ESTADO_LOGRADO,
    ESTADO_NO_EVALUADO,
    ESTADO_REQUIERE_REFORZAMIENTO,
    ESTADOS_CDA,
    evaluar_diagnostico_cognitivo,
)
from sigra.mapa_curricular import MAPA_CURRICULAR, obtener_familia_principal
from sigra.matriz_q import (
    MATRIZ_Q,
    MICROHABILIDADES,
    RESUMEN_MATRIZ_Q,
    obtener_microhabilidades_por_oa,
    verificar_grafo_microhabilidades_sin_ciclos,
)

BASE_DIR = Path(__file__).resolve().parent.parent


def _ejecutar_sesion_api(
    cliente_api,
    *,
    curso: int = 6,
    modalidad: str | None = None,
    max_preguntas: int | None = None,
    estrategia_respuesta,
) -> tuple[str, dict]:
    """Inicia y completa una sesión diagnóstica mediante la API ASGI.

    `estrategia_respuesta(pregunta, paso)` debe devolver un dict compatible con
    `POST /diagnosticos/{sesion_id}/responder`.
    """
    payload_inicio: dict = {"curso": curso}
    if modalidad is not None:
        payload_inicio["modalidad"] = modalidad
    if max_preguntas is not None:
        payload_inicio["max_preguntas"] = max_preguntas

    r_ini = cliente_api.post("/diagnosticos/iniciar", json=payload_inicio)
    assert r_ini.status_code == 200, r_ini.text
    estado = r_ini.json()
    sid = estado["sesion_id"]

    paso = 0
    while not estado["finalizada"]:
        paso += 1
        pregunta = estado["pregunta_actual"]
        payload_resp = estrategia_respuesta(pregunta, paso)
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json=payload_resp)
        assert r_resp.status_code == 200, r_resp.text
        estado = r_resp.json()
        assert paso <= 24, "La sesión no debería superar el límite máximo de preguntas."

    assert estado["resultado"] is not None
    return sid, estado["resultado"]


def _respuesta_correcta(pregunta: dict) -> str:
    pid = pregunta["pregunta_id"]
    if pid in INDICE_PREGUNTAS:
        return INDICE_PREGUNTAS[pid]["respuestas_validas"][0]
    ficha = MAPA_CURRICULAR[pregunta["oa"]]
    for idx, ej in enumerate(ficha.get("ejercicios_reforzamiento", []), start=1):
        if f"R-{pregunta['oa'].replace(' ', '-')}-{idx:02d}" == pid:
            validas = ej.get("respuestas_validas") or []
            if validas:
                return str(validas[0])
            return str(ej.get("respuesta_modelo") or ej.get("respuesta") or "")
    raise KeyError(f"No se encontró respuesta válida para {pid}")


# ---------------------------------------------------------------------------
# 1. Matriz Q y microhabilidades (local + GET /matriz-q)
# ---------------------------------------------------------------------------


def test_matriz_q_y_microhabilidades_integridad_y_endpoints(cliente_api):
    assert len(MICROHABILIDADES) == 490
    assert RESUMEN_MATRIZ_Q["total_microhabilidades"] == 490
    assert RESUMEN_MATRIZ_Q["total_oas"] == 182
    assert len(MATRIZ_Q) == 364
    assert RESUMEN_MATRIZ_Q["total_preguntas"] == 364
    assert RESUMEN_MATRIZ_Q["preguntas_individuales"] > 0
    assert RESUMEN_MATRIZ_Q["preguntas_integradas"] > 0
    assert (
        RESUMEN_MATRIZ_Q["preguntas_individuales"]
        + RESUMEN_MATRIZ_Q["preguntas_integradas"]
        == 364
    )
    assert verificar_grafo_microhabilidades_sin_ciclos() is True

    # 182/182 OA cubiertos con al menos una microhabilidad.
    for codigo_oa in MAPA_CURRICULAR:
        mhs = obtener_microhabilidades_por_oa(codigo_oa)
        assert len(mhs) >= 1, f"El OA {codigo_oa} no tiene microhabilidades en la Matriz Q."

    # 364/364 preguntas del banco indexadas en Matriz Q.
    for pregunta in BANCO_PREGUNTAS:
        assert pregunta["id"] in MATRIZ_Q

    # Endpoint global GET /matriz-q
    r_global = cliente_api.get("/matriz-q")
    assert r_global.status_code == 200
    datos_global = r_global.json()
    assert datos_global["total_oas"] == 182
    assert datos_global["total_microhabilidades"] == 490
    assert datos_global["total_preguntas"] == 364
    assert datos_global["grafo_microhabilidades_sin_ciclos"] is True
    assert datos_global["filtros"] == {"curso": None, "oa": None}

    # Endpoint filtrado por curso: GET /matriz-q?curso=5
    r_curso = cliente_api.get("/matriz-q", params={"curso": 5})
    assert r_curso.status_code == 200
    datos_curso = r_curso.json()
    assert datos_curso["filtros"] == {"curso": 5, "oa": None}
    assert datos_curso["total_oas"] > 0
    assert datos_curso["total_microhabilidades"] > 0
    assert datos_curso["total_preguntas"] == datos_curso["total_oas"] * 2
    assert all(mh["curso"] == 5 for mh in datos_curso["microhabilidades"])
    assert all(p["curso"] == 5 for p in datos_curso["preguntas"])

    # Endpoint filtrado por OA: GET /matriz-q?oa=MA05 OA 04
    r_oa = cliente_api.get("/matriz-q", params={"oa": "MA05 OA 04"})
    assert r_oa.status_code == 200
    datos_oa = r_oa.json()
    assert datos_oa["filtros"] == {"curso": None, "oa": "MA05 OA 04"}
    assert datos_oa["total_oas"] == 1
    assert datos_oa["total_preguntas"] == 2
    assert datos_oa["total_microhabilidades"] >= 1
    assert all(mh["oa"] == "MA05 OA 04" for mh in datos_oa["microhabilidades"])
    assert all(p["oa"] == "MA05 OA 04" for p in datos_oa["preguntas"])


# ---------------------------------------------------------------------------
# 2. 5 estados CDA y regla de confirmación (1 acierto nunca es `logrado`)
# ---------------------------------------------------------------------------


def test_cinco_estados_cda_y_confirmacion_un_acierto_no_es_logrado():
    # Seleccionamos 5 OAs distintos de 5.º básico para construir un perfil con los 5 estados.
    oas_5 = sorted(cod for cod, ficha in MAPA_CURRICULAR.items() if ficha["curso"] == 5)[:5]
    assert len(oas_5) == 5
    oa_logrado, oa_desarrollo, oa_reforzamiento, oa_insuficiente, oa_no_eval = oas_5

    mh_log = obtener_microhabilidades_por_oa(oa_logrado)[0]["id"]
    mh_des = obtener_microhabilidades_por_oa(oa_desarrollo)[0]["id"]
    mh_ref = obtener_microhabilidades_por_oa(oa_reforzamiento)[0]["id"]
    mh_ins = obtener_microhabilidades_por_oa(oa_insuficiente)[0]["id"]
    mh_nev = obtener_microhabilidades_por_oa(oa_no_eval)[0]["id"]

    evidencias = [
        # 2 aciertos -> logrado
        {
            "oa": oa_logrado,
            "es_correcta": True,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_log],
        },
        {
            "oa": oa_logrado,
            "es_correcta": True,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_log],
        },
        # 1 acierto + 1 error -> en_desarrollo
        {
            "oa": oa_desarrollo,
            "es_correcta": True,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_des],
        },
        {
            "oa": oa_desarrollo,
            "es_correcta": False,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_des],
        },
        # 0 aciertos + 2 errores -> requiere_reforzamiento
        {
            "oa": oa_reforzamiento,
            "es_correcta": False,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_ref],
        },
        {
            "oa": oa_reforzamiento,
            "es_correcta": False,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_ref],
        },
        # 1 solo acierto -> evidencia_insuficiente (NUNCA logrado)
        {
            "oa": oa_insuficiente,
            "es_correcta": True,
            "tipo_respuesta": "respuesta",
            "microhabilidades_requeridas": [mh_ins],
        },
        # oa_no_eval sin evidencias -> no_evaluado
    ]

    cda = evaluar_diagnostico_cognitivo(
        curso_evaluado=5,
        oas_relevantes=oas_5,
        evidencias=evidencias,
    )

    assert set(cda["resumen_estados"].keys()) == set(ESTADOS_CDA)
    por_id = {m["id"]: m for m in cda["microhabilidades"]}

    assert por_id[mh_log]["estado"] == ESTADO_LOGRADO
    assert por_id[mh_log]["requiere_confirmacion"] is False

    assert por_id[mh_des]["estado"] == ESTADO_EN_DESARROLLO
    assert por_id[mh_des]["requiere_confirmacion"] is True

    assert por_id[mh_ref]["estado"] == ESTADO_REQUIERE_REFORZAMIENTO

    # Regla crítica: 1 solo acierto jamás clasifica como `logrado`.
    assert por_id[mh_ins]["estado"] == ESTADO_EVIDENCIA_INSUFICIENTE
    assert por_id[mh_ins]["estado"] != ESTADO_LOGRADO
    assert por_id[mh_ins]["requiere_confirmacion"] is True
    assert por_id[mh_ins]["patron_error"] == "acierto_unico_requiere_confirmacion"

    assert por_id[mh_nev]["estado"] == ESTADO_NO_EVALUADO

    for estado_esperado in ESTADOS_CDA:
        assert cda["resumen_estados"][estado_esperado] >= 1


# ---------------------------------------------------------------------------
# 3. Omisión, «No sé», validación 422 y bitácora de decisiones
# ---------------------------------------------------------------------------


def test_no_se_omision_validacion_422_y_bitacora_decisiones(cliente_api):
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 6})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    # Respuesta vacía sin tipo_respuesta debe seguir devolviendo HTTP 422.
    r_vacia = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": ""})
    assert r_vacia.status_code == 422

    # Paso 1: "no_se" explícito (respuesta vacía permitida).
    r_nose = cliente_api.post(
        f"/diagnosticos/{sid}/responder",
        json={"respuesta": "", "tipo_respuesta": "no_se"},
    )
    assert r_nose.status_code == 200
    estado = r_nose.json()

    # Paso 2: "omision" explícita (respuesta vacía permitida).
    r_omision = cliente_api.post(
        f"/diagnosticos/{sid}/responder",
        json={"respuesta": "", "tipo_respuesta": "omision"},
    )
    assert r_omision.status_code == 200
    estado = r_omision.json()

    # Completamos el resto con respuestas correctas hasta finalizar.
    while not estado["finalizada"]:
        resp_ok = _respuesta_correcta(estado["pregunta_actual"])
        r_sig = cliente_api.post(
            f"/diagnosticos/{sid}/responder",
            json={"respuesta": resp_ok},
        )
        assert r_sig.status_code == 200
        estado = r_sig.json()

    resultado = estado["resultado"]
    conteo = resultado["diagnostico_cognitivo"]["conteo_respuestas"]
    assert conteo["no_se"] == 1
    assert conteo["omisiones"] == 1
    assert conteo["correctas"] >= 1
    assert conteo["total"] == len(resultado["evidencias"])

    # Verificar diferenciación explícita en las evidencias.
    assert resultado["evidencias"][0]["tipo_respuesta"] == "no_se"
    assert resultado["evidencias"][1]["tipo_respuesta"] == "omision"

    # Verificar bitácora de decisiones paso a paso con justificación.
    bitacora = resultado["bitacora_decisiones"]
    assert len(bitacora) == len(resultado["evidencias"])
    for indice, entrada in enumerate(bitacora, start=1):
        assert entrada["paso"] == indice
        assert entrada["oa"] == resultado["evidencias"][indice - 1]["oa"]
        assert entrada["pregunta_id"] == resultado["evidencias"][indice - 1]["pregunta_id"]
        assert entrada["decision"]
        assert isinstance(entrada["justificacion"], str) and len(entrada["justificacion"].strip()) > 5


# ---------------------------------------------------------------------------
# 4 y 5. 4 perfiles ficticios anónimos en 6.º básico + Informe grupal
# ---------------------------------------------------------------------------


def test_cuatro_perfiles_ficticios_6to_basico_e_informe_grupal(cliente_api):
    # Perfil 1: Consolidado (acierta todo).
    sid_1, res_1 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="breve",
        estrategia_respuesta=lambda pregunta, _paso: {"respuesta": _respuesta_correcta(pregunta)},
    )
    inf_1 = res_1["informe_pedagogico"]
    assert len(inf_1["fortalezas_matematicas"]) > 0
    assert len(inf_1["brechas_aprendizaje"]) == 0
    assert inf_1["clasificacion_global_curso_inferior"] is False
    assert res_1["estado_diagnostico"] == "aprendizajes_de_entrada_logrados"

    # Perfil 2: Brecha focalizada en 1 familia (falla solo la 1.ª familia y acierta el resto).
    familia_con_brecha: dict[str, str | None] = {"id": None}

    def estrategia_focalizada(pregunta: dict, _paso: int) -> dict:
        fam_actual = obtener_familia_principal(pregunta["oa"])
        if familia_con_brecha["id"] is None:
            familia_con_brecha["id"] = fam_actual
        if fam_actual == familia_con_brecha["id"]:
            return {"respuesta": "999999"}
        return {"respuesta": _respuesta_correcta(pregunta)}

    sid_2, res_2 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="completa",
        estrategia_respuesta=estrategia_focalizada,
    )
    inf_2 = res_2["informe_pedagogico"]
    assert inf_2["clasificacion_global_curso_inferior"] is False
    familias_2 = inf_2["nivel_referencial_por_familia"]["familias"]
    otras_familias = [f for f in familias_2 if f["familia_id"] != familia_con_brecha["id"]]
    assert len(otras_familias) >= 1
    assert any(f["estado"] == "consolidado" for f in otras_familias)

    # Perfil 3: Brecha profunda multi-curso (falla en cadena en modalidad 16 preguntas).
    sid_3, res_3 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="completa",
        max_preguntas=16,
        estrategia_respuesta=lambda _pregunta, _paso: {"respuesta": "999999"},
    )
    inf_3 = res_3["informe_pedagogico"]
    assert res_3["max_preguntas"] == 16
    assert inf_3["clasificacion_global_curso_inferior"] is False
    assert len(inf_3["prerrequisitos_pendientes"]) >= 1
    rutas_3 = inf_3["rutas_personalizadas_reforzamiento"]
    assert len(rutas_3) >= 1

    # Verificar ordenamiento desde prerrequisito basal hasta OA de entrada.
    rutas_con_descenso = [r for r in rutas_3 if len(r["pasos"]) >= 2]
    assert len(rutas_con_descenso) >= 1
    for ruta in rutas_con_descenso:
        pasos = ruta["pasos"]
        assert pasos[0]["rol_en_ruta"] == "prerrequisito_basal"
        assert pasos[-1]["rol_en_ruta"] == "oa_objetivo_entrada"
        assert pasos[0]["oa"] == ruta["oa_inicio_sugerido"]
        assert pasos[-1]["oa"] == ruta["oa_objetivo_entrada"]
        assert [p["orden"] for p in pasos] == list(range(1, len(pasos) + 1))
        cursos_pasos = [p["curso_oa"] for p in pasos if p.get("curso_oa") is not None]
        assert cursos_pasos == sorted(cursos_pasos)

    # Perfil 4: Perfil «No sé» / omisiones.
    def estrategia_no_se_omision(_pregunta: dict, paso: int) -> dict:
        if paso % 2 == 1:
            return {"respuesta": "", "tipo_respuesta": "no_se"}
        return {"respuesta": "", "tipo_respuesta": "omision"}

    sid_4, res_4 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="breve",
        estrategia_respuesta=estrategia_no_se_omision,
    )
    conteo_4 = res_4["diagnostico_cognitivo"]["conteo_respuestas"]
    assert conteo_4["no_se"] > 0
    assert conteo_4["omisiones"] > 0
    recs_4 = res_4["informe_pedagogico"]["recomendaciones_docentes"]
    assert 3 <= len(recs_4) <= 5
    assert any("no sé" in r.lower() or "omitid" in r.lower() for r in recs_4)

    # Informe grupal con los 4 perfiles ficticios vía sesion_id.
    payload_grupal = {
        "curso": 6,
        "sesiones": [
            {"etiqueta_anonima": "Estudiante 1", "sesion_id": sid_1},
            {"etiqueta_anonima": "Estudiante 2", "sesion_id": sid_2},
            {"etiqueta_anonima": "Estudiante 3", "sesion_id": sid_3},
            {"etiqueta_anonima": "Estudiante 4", "sesion_id": sid_4},
        ],
    }
    r_grupal = cliente_api.post("/diagnosticos/informe-grupal", json=payload_grupal)
    assert r_grupal.status_code == 200, r_grupal.text
    grupal = r_grupal.json()

    assert grupal["curso"] == 6
    assert grupal["total_estudiantes"] == 4
    assert grupal["clasificacion_global_curso_inferior"] is False
    assert len(grupal["agrupamientos_flexibles"]) > 0
    assert len(grupal["brechas_comunes"]) > 0
    assert len(grupal["recomendaciones_docentes_curso"]) >= 3
    assert "anónim" in grupal["nota_privacidad"].lower()
    assert "sin datos personales" in grupal["nota_privacidad"].lower()

    # HTTP 404 con sesion_id inexistente.
    r_404 = cliente_api.post(
        "/diagnosticos/informe-grupal",
        json={
            "curso": 6,
            "sesiones": [{"etiqueta_anonima": "Estudiante 1", "sesion_id": "sesion_inexistente_xyz"}],
        },
    )
    assert r_404.status_code == 404

    # HTTP 422 con campos extra prohibidos (tanto en raíz como en un ítem).
    r_422_raiz = cliente_api.post(
        "/diagnosticos/informe-grupal",
        json={
            "curso": 6,
            "sesiones": [{"etiqueta_anonima": "Estudiante 1", "sesion_id": sid_1}],
            "nombre_docente": "Campo prohibido",
        },
    )
    assert r_422_raiz.status_code == 422

    r_422_item = cliente_api.post(
        "/diagnosticos/informe-grupal",
        json={
            "curso": 6,
            "sesiones": [
                {
                    "etiqueta_anonima": "Estudiante 1",
                    "sesion_id": sid_1,
                    "rut": "12345678-9",
                }
            ],
        },
    )
    assert r_422_item.status_code == 422


# ---------------------------------------------------------------------------
# 6. Interfaz web (GET /)
# ---------------------------------------------------------------------------


def test_interfaz_contiene_controles_cda_no_se_e_informe_grupal(cliente_interfaz):
    r_home = cliente_interfaz.get("/")
    assert r_home.status_code == 200
    html = r_home.text

    for marcador in (
        "btn-no-se",
        "btn-agregar-grupo",
        "btn-informe-grupal",
        "panel-informe-grupal",
        "Diagnóstico por microhabilidades (CDA)",
    ):
        assert marcador in html, f"Falta el elemento '{marcador}' en la interfaz web."


def test_interfaz_separa_vista_estudiante_y_panel_docente_privado(cliente_interfaz):
    r_home = cliente_interfaz.get("/")
    assert r_home.status_code == 200
    html = r_home.text

    for marcador in (
        "btn-vista-estudiante",
        "btn-vista-docente",
        "vista-estudiante",
        "panel-cierre-estudiante",
        "btn-descargar-paquete-docente",
        "vista-docente",
        "input-archivos-docente",
        "select-estudiante-docente",
        "mapaEtiquetaANombre",
    ):
        assert marcador in html, f"Falta el marcador '{marcador}' en la interfaz web."

    coincidencia = re.search(
        r'<section[^>]*id="panel-cierre-estudiante"[^>]*>(.*?)</section>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    assert coincidencia is not None, "No se encontró el bloque <section id='panel-cierre-estudiante'>."
    bloque_cierre = coincidencia.group(1)
    bloque_cierre_lower = bloque_cierre.lower()

    assert "<table" not in bloque_cierre_lower
    assert "<thead" not in bloque_cierre_lower
    assert "requiere_apoyo" not in bloque_cierre_lower
    assert "requiere apoyo" not in bloque_cierre_lower


def test_informe_grupal_desde_resultados_json_de_distintos_pcs(cliente_api):
    # Simula 3 resultados exportados en .json desde 3 PCs distintos (sin compartir sesion_id).
    _sid_1, res_1 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="breve",
        estrategia_respuesta=lambda pregunta, _paso: {"respuesta": _respuesta_correcta(pregunta)},
    )
    _sid_2, res_2 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="breve",
        estrategia_respuesta=lambda _pregunta, _paso: {"respuesta": "999999"},
    )
    _sid_3, res_3 = _ejecutar_sesion_api(
        cliente_api,
        curso=6,
        modalidad="breve",
        estrategia_respuesta=lambda _pregunta, paso: (
            {"respuesta": "", "tipo_respuesta": "no_se"}
            if paso % 2 == 1
            else {"respuesta": "", "tipo_respuesta": "omision"}
        ),
    )

    # Serialización/deserialización JSON como ocurriría al transferir archivos entre distintos PCs.
    res_pc_1 = json.loads(json.dumps(res_1))
    res_pc_2 = json.loads(json.dumps(res_2))
    res_pc_3 = json.loads(json.dumps(res_3))

    payload_multi_pc = {
        "curso": 6,
        "sesiones": [
            {"etiqueta_anonima": "Estudiante 1", "resultado": res_pc_1},
            {"etiqueta_anonima": "Estudiante 2", "resultado": res_pc_2},
            {"etiqueta_anonima": "Estudiante 3", "resultado": res_pc_3},
        ],
    }
    r_grupal = cliente_api.post("/diagnosticos/informe-grupal", json=payload_multi_pc)
    assert r_grupal.status_code == 200, r_grupal.text
    grupal = r_grupal.json()

    assert grupal["total_estudiantes"] == 3
    assert len(grupal["agrupamientos_flexibles"]) > 0
    assert grupal["clasificacion_global_curso_inferior"] is False

    # Confirmar rechazo HTTP 422 (extra="forbid") si se intenta enviar nombre_local dentro de una sesión.
    r_422_nombre_local = cliente_api.post(
        "/diagnosticos/informe-grupal",
        json={
            "curso": 6,
            "sesiones": [
                {
                    "etiqueta_anonima": "Estudiante 1",
                    "resultado": res_pc_1,
                    "nombre_local": "Sofía Pérez",
                }
            ],
        },
    )
    assert r_422_nombre_local.status_code == 422


# ---------------------------------------------------------------------------
# 7. Documentación metodológica (docs/marco_metodologico.md)
# ---------------------------------------------------------------------------


def test_documentacion_marco_metodologico_completa_y_verificada():
    ruta_doc = BASE_DIR / "docs" / "marco_metodologico.md"
    assert ruta_doc.exists(), "No existe docs/marco_metodologico.md"

    contenido = ruta_doc.read_text(encoding="utf-8")
    contenido_lower = contenido.lower()

    # Distingue explícitamente los tres niveles de validación.
    assert "validación técnica" in contenido_lower
    assert "revisión pedagógica" in contenido_lower
    assert "validación empírica" in contenido_lower
    assert "pendiente" in contenido_lower

    # Cita fuentes curriculares y metodológicas verificadas.
    for referencia in (
        "curriculumnacional.cl",
        "Daro",
        "Confrey",
        "Thompson",
        "Zhang",
        "Effatpanah",
        "Coherence Map",
    ):
        assert referencia in contenido, f"Falta la referencia verificada '{referencia}' en marco_metodologico.md"
