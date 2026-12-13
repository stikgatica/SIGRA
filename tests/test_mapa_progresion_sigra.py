"""Pruebas integrales del Mapa de Progresión Curricular SIGRA (1.º a 8.º básico).

Verifica la taxonomía propia SIGRA (182 OA, 6 Familias Diagnósticas, 18 Subcampos,
364 preguntas), el motor adaptativo con distractores, rutas alternativas y OA
fundacionales, la privacidad local y la ausencia total de términos residuales.
"""

from __future__ import annotations

import json
import re
import pytest

from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.mapa_curricular import (
    FAMILIAS_SIGRA,
    MAPA_CURRICULAR,
    NOMBRE_MAPA,
    obtener_habilidades_fundamentales_ingreso,
    obtener_retroceso_principal,
    obtener_retrocesos_alternativos,
    obtener_subcampo,
    verificar_grafo_sin_ciclos,
)
from sigra.motor import MotorSIGRA, construir_mensaje_humano_multimodal
from sigra.motor_adaptativo import MotorDiagnosticoAdaptativo, motor_diagnostico_por_defecto
from sigra.trazas import obtener_logger

_PATRON_TERCERO = re.compile(r"\b" + "re" + "am" + r"\b", re.IGNORECASE)
_PNG_1X1_DATA_URL = (
    "data:image/png;base64,"
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)


def test_mapa_y_api_exponen_182_oa_6_familias_364_preguntas_sin_terminos_residuales(cliente_api):
    assert len(MAPA_CURRICULAR) == 182
    assert len(FAMILIAS_SIGRA) == 6
    assert len(BANCO_PREGUNTAS) >= 364
    assert verificar_grafo_sin_ciclos() is True
    assert "SIGRA" in NOMBRE_MAPA

    # Verificar que los 18 subcampos están declarados en las 6 familias
    subcampos = {sc for fam in FAMILIAS_SIGRA.values() for sc in fam.get("subcampos", [])}
    assert len(subcampos) == 18

    # Verificar salud y mapa en la API (usando ClienteASGI)
    r_salud = cliente_api.get("/salud")
    assert r_salud.status_code == 200
    salud = r_salud.json()
    assert salud["total_oas"] == 182
    assert salud["total_familias_sigra"] == 6
    assert salud["total_preguntas"] >= 364
    assert not _PATRON_TERCERO.search(json.dumps(salud, ensure_ascii=False))

    r_mapa = cliente_api.get("/mapa-curricular")
    assert r_mapa.status_code == 200
    mapa_api = r_mapa.json()
    assert mapa_api["total_familias_sigra"] == 6
    assert len(mapa_api["familias_sigra"]) == 6
    assert mapa_api["grafo_sin_ciclos"] is True
    assert not _PATRON_TERCERO.search(json.dumps(mapa_api, ensure_ascii=False))
    assert not _PATRON_TERCERO.search(json.dumps(MAPA_CURRICULAR, ensure_ascii=False))


@pytest.mark.parametrize("curso", [1, 2, 3, 4, 5, 6, 7, 8])
def test_diagnostico_completo_1_a_8_incluye_desglose_por_familia_subcampo_contenido_y_habilidad(
    cliente_api, curso
):
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": curso, "max_preguntas": 6})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    while not estado["finalizada"]:
        p = estado["pregunta_actual"]
        resp_ok = INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp_ok})
        assert r_resp.status_code == 200
        estado = r_resp.json()

    res = estado["resultado"]
    assert res["curso_evaluado"] == curso
    assert len(res["familias_evaluadas"]) >= 1
    assert len(res["nivel_por_familia"]) >= 1
    assert len(res["nivel_por_contenido"]) >= 1
    assert len(res["nivel_por_habilidad"]) >= 1

    # Comprobar campos clave de familia, subcampo, contenido y habilidad
    for fam in res["nivel_por_familia"]:
        assert fam["familia_id"] in FAMILIAS_SIGRA
        assert fam["familia_nombre"]
        assert isinstance(fam["subcampos_evaluados"], list)
    assert any(len(fam["subcampos_evaluados"]) >= 1 for fam in res["nivel_por_familia"])

    for cont in res["nivel_por_contenido"]:
        assert cont["codigo"] in MAPA_CURRICULAR
        assert cont["familia_principal"] in FAMILIAS_SIGRA
        assert cont["subcampo"]

    for hab in res["nivel_por_habilidad"]:
        assert hab["habilidad"]
        assert hab["subcampo"]
        assert hab["familia_nombre"]


@pytest.mark.parametrize("curso", [7, 8])
def test_diagnostico_explicito_7mo_y_8vo_basico_con_retroceso_y_marca_docente(cliente_api, curso):
    """Verifica el flujo adaptativo completo en 7.º y 8.º básico con errores reiterados."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": curso, "max_preguntas": 8})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    oa_inicial = estado["pregunta_actual"]["oa"]
    pasos = 0
    while not estado["finalizada"] and pasos < 8:
        p = estado["pregunta_actual"]
        # Falla el OA inicial para forzar retroceso; acierta en prerrequisitos
        if p["oa"] == oa_inicial:
            resp = "999999"
        else:
            resp = INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp})
        assert r_resp.status_code == 200
        estado = r_resp.json()
        pasos += 1

    res = estado["resultado"]
    assert res["curso_evaluado"] == curso
    assert len(res["ruta_recorrida"]) >= 2

    # Confirmar que los OA de 7.º y 8.º básico en el mapa mantienen estado pendiente_revision_docente
    oas_curso = [f for f in MAPA_CURRICULAR.values() if f["curso"] == curso]
    assert len(oas_curso) >= 17
    assert all(f["estado_validacion"] == "pendiente_revision_docente" for f in oas_curso)


def test_identificacion_dificultad_por_distractor_errores_por_respuesta():
    """Al responder un distractor registrado en `errores_por_respuesta`, identifica
    la dificultad matemática exacta y sugiere el OA de retroceso correspondiente."""
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=7, max_preguntas=8, oas_iniciales=["MA06 OA 04"])
    sid = est["sesion_id"]

    # En P-MA06-04-A, "4%" es un distractor mapeado en errores_por_respuesta -> MA05 OA 10
    r1 = motor.registrar_respuesta(sid, "4%")
    eval_1 = r1["ultima_evaluacion"]
    assert eval_1["es_correcta"] is False
    assert eval_1["fuente_diagnostico"] == "errores_por_respuesta"
    assert eval_1["codigo_error"] == "ERR-MA06-04-01"
    assert "denominador 4" in eval_1["dificultad_matematica"].lower()
    assert eval_1["oa_retroceso_sugerido"] == "MA05 OA 10"


def test_exploracion_prerrequisito_alternativo_tras_dominar_principal_y_volver_a_fallar():
    """Cuando el estudiante falla MA05 OA 04 (0/2), domina su retroceso principal (MA04 OA 06),
    regresa a MA05 OA 04 y vuelve a fallar, el motor explora `oa_retroceso_alternativos`."""
    principal = obtener_retroceso_principal("MA05 OA 04")
    alternativos = obtener_retrocesos_alternativos("MA05 OA 04")
    assert principal == "MA04 OA 06"
    assert len(alternativos) >= 1

    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=6, max_preguntas=10, oas_iniciales=["MA05 OA 04"])
    sid = est["sesion_id"]

    # 1. Falla las dos variantes de MA05 OA 04 -> desciende al principal MA04 OA 06
    est = motor.registrar_respuesta(sid, "999999")
    est = motor.registrar_respuesta(sid, "999999")
    assert est["pregunta_actual"]["oa"] == principal

    # 2. Domina el prerrequisito principal MA04 OA 06 (2/2) -> regresa a MA05 OA 04
    for _ in range(2):
        pid = est["pregunta_actual"]["pregunta_id"]
        est = motor.registrar_respuesta(sid, INDICE_PREGUNTAS[pid]["respuestas_validas"][0])
    assert est["pregunta_actual"]["oa"] == "MA05 OA 04"
    assert est["pregunta_actual"]["es_retorno_reforzamiento"] is True

    # 3. Vuelve a fallar en el retorno -> debe explorar un prerrequisito alternativo
    est = motor.registrar_respuesta(sid, "999999")
    assert est["finalizada"] is False
    assert est["pregunta_actual"]["oa"] in alternativos


def test_oa_fundacional_registra_habilidades_fundamentales_ingreso():
    """Un OA fundacional (sin prerrequisito escolar previo) informa explícitamente
    sus `habilidades_fundamentales_ingreso` al detectar brechas."""
    hab_esperadas = obtener_habilidades_fundamentales_ingreso("MA01 OA 01")
    assert len(hab_esperadas) >= 1

    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=1, max_preguntas=6, oas_iniciales=["MA01 OA 01"])
    sid = est["sesion_id"]

    est = motor.registrar_respuesta(sid, "9999")
    est = motor.registrar_respuesta(sid, "9999")

    assert est["finalizada"] is True
    res = est["resultado"]
    assert res["estado_diagnostico"] == "completado_con_brechas"
    assert res["punto_partida_sugerido"]["oa"] == "MA01 OA 01"
    assert res["punto_partida_sugerido"]["habilidades_fundamentales_ingreso"] == hab_esperadas
    assert res["nivel_por_contenido"][0]["habilidades_fundamentales_ingreso"] == hab_esperadas


def test_privacidad_rechaza_campos_personales_422_e_interfaz_muestra_secciones_sigra(
    cliente_api, cliente_interfaz
):
    # La API rechaza cualquier campo personal (nombre, rut, correo) con HTTP 422
    for campo_personal in (
        {"curso": 6, "nombre": "Ana Pérez"},
        {"curso": 7, "rut": "12.345.678-9"},
        {"curso": 8, "correo": "estudiante@escuela.cl"},
    ):
        resp = cliente_api.post("/diagnosticos/iniciar", json=campo_personal)
        assert resp.status_code == 422
        assert resp.json()["codigo"] == "entrada_invalida"

    # La interfaz web muestra las secciones del Mapa de Progresión Curricular SIGRA sin términos residuales
    r_ui = cliente_interfaz.get("/")
    assert r_ui.status_code == 200
    html = r_ui.text
    assert "Mapa de Progresión Curricular SIGRA" in html
    assert "Nivel alcanzado" in html
    assert "Familia" in html
    assert not _PATRON_TERCERO.search(html)


def test_subcampos_perimetro_area_y_volumen_corregidos():
    """Verifica que los 9 OA de perímetro, área y volumen pertenecen al subcampo correcto."""
    oas_esperados = [
        "MA05 OA 22",
        "MA03 OA 21",
        "MA04 OA 23",
        "MA05 OA 21",
        "MA06 OA 18",
        "MA06 OA 19",
        "MA07 OA 11",
        "MA07 OA 13",
        "MA08 OA 11",
    ]
    for codigo in oas_esperados:
        assert codigo in MAPA_CURRICULAR
        assert obtener_subcampo(codigo) == "perimetro_area_y_volumen"
        assert MAPA_CURRICULAR[codigo]["subcampo"] == "perimetro_area_y_volumen"


def test_modalidad_breve_6to_con_errores_reiterados_baja_y_evalua_al_menos_dos_familias(
    cliente_api,
):
    """En 6.º básico modalidad breve (10 preguntas), fallar reiteradamente activa descenso
    al prerrequisito, pero `max_descensos_por_rama` permite evaluar >= 2 familias distintas."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 10})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]
    assert estado["modalidad"] == "breve"
    assert estado["max_preguntas"] == 10
    assert estado["max_descensos_por_rama"] == 2

    while not estado["finalizada"]:
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        estado = r_resp.json()

    res = estado["resultado"]
    assert res["modalidad"] == "breve"
    assert res["max_preguntas"] == 10
    assert res["max_descensos_por_rama"] == 2
    assert len(res["descensos_detectados"]) >= 1
    assert len(res["familias_evaluadas"]) >= 2
    assert len(res["nivel_por_familia"]) >= 2


@pytest.mark.parametrize(
    ("payload", "modalidad_esp", "max_preg_esp", "max_desc_esp"),
    [
        ({"curso": 6, "modalidad": "breve"}, "breve", 10, 2),
        ({"curso": 6, "modalidad": "completa"}, "completa", 16, 3),
        ({"curso": 6, "max_preguntas": 10}, "breve", 10, 2),
        ({"curso": 6, "max_preguntas": 16}, "completa", 16, 3),
        ({"curso": 6, "max_preguntas": 20}, "completa", 20, 4),
    ],
)
def test_modalidades_10_16_20_y_campos_de_descenso_en_api(
    cliente_api, payload, modalidad_esp, max_preg_esp, max_desc_esp
):
    """Verifica las modalidades breve/completa y presupuestos 10, 16 y 20 en POST /diagnosticos/iniciar."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json=payload)
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    assert estado["modalidad"] == modalidad_esp
    assert estado["max_preguntas"] == max_preg_esp
    assert estado["max_descensos_por_rama"] == max_desc_esp
    assert estado["descensos_detectados"] == []

    # Dos errores en el primer OA disparan un descenso registrado en `descensos_detectados`
    for _ in range(2):
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        estado = r_resp.json()

    assert len(estado["descensos_detectados"]) >= 1
    primer_desc = estado["descensos_detectados"][0]
    assert {"desde_oa", "desde_curso", "hacia_oa", "hacia_curso", "motivo"} <= set(
        primer_desc.keys()
    )


def test_explicacion_rag_post_diagnostico_con_brecha_en_ma05_oa_04(cliente_api):
    """Verifica que POST /diagnosticos/{id}/explicacion tiene respaldo RAG para MA05 OA 04 (6.º básico)."""
    est = motor_diagnostico_por_defecto.iniciar_sesion(
        curso=6, max_preguntas=4, oas_iniciales=["MA05 OA 04"]
    )
    sid = est["sesion_id"]

    # Falla MA05 OA 04 (0/2) -> baja a su prerrequisito principal MA04 OA 06
    for _ in range(2):
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        est = r_resp.json()

    # Domina MA04 OA 06 (2/2) -> finaliza con brecha focalizada en MA05 OA 04
    while not est["finalizada"]:
        pid = est["pregunta_actual"]["pregunta_id"]
        resp_ok = INDICE_PREGUNTAS[pid]["respuestas_validas"][0]
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp_ok})
        assert r_resp.status_code == 200
        est = r_resp.json()

    assert est["resultado"]["punto_partida_sugerido"]["oa"] == "MA05 OA 04"

    r_exp = cliente_api.post(f"/diagnosticos/{sid}/explicacion")
    assert r_exp.status_code == 200
    exp = r_exp.json()
    assert exp["sin_respaldo"] is False
    assert len(exp["fuentes"]) >= 1


@pytest.mark.parametrize("curso", [1, 2, 3, 4, 5, 6, 7, 8])
def test_explicacion_rag_post_diagnostico_con_respaldo_en_los_8_cursos(cliente_api, curso):
    """Verifica que POST /diagnosticos/{id}/explicacion entrega respaldo RAG en todos los cursos 1.º a 8.º."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": curso, "max_preguntas": 6})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    while not estado["finalizada"]:
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        estado = r_resp.json()

    assert estado["resultado"]["punto_partida_sugerido"] is not None

    r_exp = cliente_api.post(f"/diagnosticos/{sid}/explicacion")
    assert r_exp.status_code == 200
    exp = r_exp.json()
    assert exp["sin_respaldo"] is False
    assert len(exp["fuentes"]) >= 1


def test_interfaz_contiene_selector_modalidades_10_16_20_e_indicador_descensos(cliente_interfaz):
    """Verifica que interfaz/index.html incluye selector 10/16/20 y badges de descenso."""
    r_ui = cliente_interfaz.get("/")
    assert r_ui.status_code == 200
    html = r_ui.text

    assert 'id="modalidad-diagnostico"' in html
    assert 'value="10"' in html
    assert 'value="16"' in html
    assert 'value="20"' in html
    assert "badge-descenso" in html
    assert "bloque-descensos" in html
    assert "Descenso a" in html


def test_desarrollo_escrito_en_responder_no_altera_correccion_y_se_guarda_en_evidencias(
    cliente_api,
):
    """Enviar `desarrollo_escrito` en POST /diagnosticos/{id}/responder conserva la
    corrección determinista y registra el desarrollo en las evidencias de la sesión."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 4})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    # Pregunta 1: respuesta correcta + desarrollo escrito
    p1 = estado["pregunta_actual"]
    resp_ok = INDICE_PREGUNTAS[p1["pregunta_id"]]["respuestas_validas"][0]
    desarrollo_1 = "Ordené los datos del problema y calculé el resultado paso a paso."
    r_1 = cliente_api.post(
        f"/diagnosticos/{sid}/responder",
        json={"respuesta": resp_ok, "desarrollo_escrito": desarrollo_1},
    )
    assert r_1.status_code == 200
    est_1 = r_1.json()
    assert est_1["ultima_evaluacion"]["es_correcta"] is True

    # Pregunta 2: respuesta incorrecta + desarrollo escrito
    desarrollo_2 = "Sumé los denominadores directamente sin buscar común denominador."
    r_2 = cliente_api.post(
        f"/diagnosticos/{sid}/responder",
        json={"respuesta": "999999", "desarrollo_escrito": desarrollo_2},
    )
    assert r_2.status_code == 200
    est_2 = r_2.json()
    assert est_2["ultima_evaluacion"]["es_correcta"] is False

    # Verificar que ambos desarrollos quedaron guardados en las evidencias de la sesión
    r_res = cliente_api.get(f"/diagnosticos/{sid}/resultado")
    assert r_res.status_code == 200
    evidencias = r_res.json()["evidencias"]
    assert len(evidencias) >= 2
    assert evidencias[0]["es_correcta"] is True
    assert evidencias[0]["desarrollo_escrito"] == desarrollo_1
    assert evidencias[1]["es_correcta"] is False
    assert evidencias[1]["desarrollo_escrito"] == desarrollo_2


def test_explicacion_mini_plan_sin_cuerpo_y_con_desarrollo_y_pizarra_png(cliente_api):
    """POST /diagnosticos/{id}/explicacion funciona sin cuerpo (retrocompatible) y con
    {desarrollo_escrito, imagen_pizarra_base64}, devolviendo el mini-plan en 3 bloques."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 4})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    while not estado["finalizada"]:
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        estado = r_resp.json()

    assert estado["resultado"]["punto_partida_sugerido"] is not None

    # 1) Llamada sin cuerpo (retrocompatible)
    r_sin = cliente_api.post(f"/diagnosticos/{sid}/explicacion")
    assert r_sin.status_code == 200
    exp_sin = r_sin.json()
    assert exp_sin["formato"] == "mini_plan"
    assert exp_sin["tiene_pizarra"] is False
    assert exp_sin["sin_respaldo"] is False
    assert len(exp_sin["fuentes"]) >= 1
    assert "1. Diagnóstico de errores y análisis de pizarras" in exp_sin["respuesta"]
    assert "2. Prioridades de nivelación curricular" in exp_sin["respuesta"]
    assert "3. Acciones concretas para el aula" in exp_sin["respuesta"]

    # 2) Llamada con desarrollo escrito e imagen PNG 1x1 válida en base64
    r_con = cliente_api.post(
        f"/diagnosticos/{sid}/explicacion",
        json={
            "desarrollo_escrito": "Intenté multiplicar numerador y denominador por 2.",
            "imagen_pizarra_base64": _PNG_1X1_DATA_URL,
        },
    )
    assert r_con.status_code == 200
    exp_con = r_con.json()
    assert exp_con["formato"] == "mini_plan"
    assert exp_con["tiene_pizarra"] is True
    assert exp_con["sin_respaldo"] is False
    assert len(exp_con["fuentes"]) >= 1
    assert "1. Diagnóstico de errores y análisis de pizarras" in exp_con["respuesta"]
    assert "2. Prioridades de nivelación curricular" in exp_con["respuesta"]
    assert "3. Acciones concretas para el aula" in exp_con["respuesta"]


@pytest.mark.parametrize(
    "payload_invalido",
    [
        {"imagen_pizarra_base64": "no-es-png-ni-data-url"},
        {"imagen_pizarra_base64": "data:image/png;base64,aG9sYQ=="},
        {"imagen_pizarra_base64": "data:image/jpeg;base64,/9j/4AAQSkZJRg=="},
        {"imagen_pizarra_base64": "data:image/png;base64,%%%invalido%%%"},
        {"desarrollo_escrito": "Paso 1", "nombre": "Ana"},
    ],
)
def test_explicacion_rechaza_422_png_invalido_o_campos_extra(cliente_api, payload_invalido):
    """POST /diagnosticos/{id}/explicacion rechaza con HTTP 422 imágenes PNG inválidas
    o campos extra prohibidos como `nombre`."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 5, "max_preguntas": 4})
    assert r_ini.status_code == 200
    sid = r_ini.json()["sesion_id"]

    r_exp = cliente_api.post(f"/diagnosticos/{sid}/explicacion", json=payload_invalido)
    assert r_exp.status_code == 422
    assert r_exp.json()["codigo"] == "entrada_invalida"


def test_motor_multimodal_real_construye_bloques_y_no_registra_imagen_ni_desarrollo_en_logs(
    tmp_path,
):
    """Verifica construir_mensaje_humano_multimodal, MotorSIGRA.consultar en modo real con
    invocador de 3 argumentos, analisis_visual_aplicado==True y trazas limpias."""
    # 1) Construcción directa del mensaje humano multimodal y texto simple
    assert construir_mensaje_humano_multimodal("Solo texto", None) == "Solo texto"
    bloques = construir_mensaje_humano_multimodal("Texto con pizarra", _PNG_1X1_DATA_URL)
    assert isinstance(bloques, list)
    assert len(bloques) == 2
    assert bloques[0] == {"type": "text", "text": "Texto con pizarra"}
    assert bloques[1] == {"type": "image_url", "image_url": {"url": _PNG_1X1_DATA_URL}}

    # 2) Invocación de MotorSIGRA en modo real con invocador de 3 argumentos
    captura: dict = {}
    desarrollo_sensible = "DESARROLLO_UNICO_PRIVADO_789_PASO_A_PASO"

    def recuperador_falso(_pregunta: str, _k: int) -> list[dict]:
        return [
            {
                "contenido": "Para sumar fracciones con distinto denominador, busca el mínimo común múltiplo.",
                "fuente": "fracciones_guia.md",
            }
        ]

    def invocador_multimodal(
        prompt_sistema: str,
        prompt_usuario: str,
        imagen_pizarra_base64: str | None,
    ) -> tuple[str, dict]:
        captura["prompt_sistema"] = prompt_sistema
        captura["prompt_usuario"] = prompt_usuario
        captura["imagen_pizarra_base64"] = imagen_pizarra_base64
        captura["mensaje_humano"] = construir_mensaje_humano_multimodal(
            prompt_usuario, imagen_pizarra_base64
        )
        return (
            "1. Análisis de tu desarrollo: Se observa un error al operar denominadores [1].\n"
            "2. Explicación paso a paso: Iguala denominadores usando el MCM [1].\n"
            "3. Estrategia de práctica: Resuelve 3 ejercicios similares [1].",
            {"input_tokens": 120, "output_tokens": 60},
        )

    archivo_log = tmp_path / "trazas_multimodal.jsonl"
    logger = obtener_logger(ruta_archivo=archivo_log)
    try:
        motor = MotorSIGRA(
            recuperador_custom=recuperador_falso,
            invocador_llm_custom=invocador_multimodal,
        )
        res = motor.consultar(
            pregunta="Explica paso a paso cómo sumar fracciones con distinto denominador",
            curso=6,
            k=2,
            formato="mini_plan",
            modo_forzado="real",
            oa="MA06 OA 05",
            desarrollo_escrito=desarrollo_sensible,
            imagen_pizarra_base64=_PNG_1X1_DATA_URL,
            dificultad_detectada="Suma de denominadores sin equivalencia",
        )
    finally:
        for handler in list(logger.handlers):
            if getattr(handler, "baseFilename", None) == str(archivo_log):
                handler.close()
                logger.removeHandler(handler)

    assert res["modo"] == "real"
    assert res["formato"] == "mini_plan"
    assert res["tiene_pizarra"] is True
    assert res["analisis_visual_aplicado"] is True
    assert res["sin_respaldo"] is False
    assert res["fuentes"] == ["fracciones_guia.md"]

    assert captura["imagen_pizarra_base64"] == _PNG_1X1_DATA_URL
    assert isinstance(captura["mensaje_humano"], list)
    assert captura["mensaje_humano"][0]["type"] == "text"
    assert captura["mensaje_humano"][1]["type"] == "image_url"
    assert captura["mensaje_humano"][1]["image_url"]["url"] == _PNG_1X1_DATA_URL

    # 3) Verificar que el log JSONL NO contiene la imagen base64 ni el texto del desarrollo
    contenido_log = archivo_log.read_text(encoding="utf-8")
    assert "consulta_completada" in contenido_log
    assert '"tiene_pizarra": true' in contenido_log
    assert '"tiene_desarrollo": true' in contenido_log
    assert _PNG_1X1_DATA_URL not in contenido_log
    assert "iVBORw0KGgo" not in contenido_log
    assert desarrollo_sensible not in contenido_log


def test_interfaz_contiene_pizarra_desarrollo_y_sin_frase_no_escribas_tu_nombre(cliente_interfaz):
    """Verifica que GET / incluye la pizarra interactiva y el desarrollo escrito, sin la frase obsoleta."""
    r_ui = cliente_interfaz.get("/")
    assert r_ui.status_code == 200
    html = r_ui.text

    assert "pizarra-desarrollo" in html
    assert "btn-pizarra-lapiz" in html
    assert "btn-pizarra-borrador" in html
    assert "btn-pizarra-limpiar" in html
    assert "desarrollo-escrito" not in html
    assert "desarrollo_escrito" not in html
    for marcador in ("btn-color-azul", "btn-color-rojo", "btn-color-verde"):
        assert marcador in html
    assert "Pizarra de resolución" in html
    assert "eval-grid" in html
    assert "860px" in html
    assert "Tu desarrollo (opcional)" not in html
    assert "no escribas tu nombre" not in html.lower()


def test_progresion_coherente_ecuaciones_ma04_oa_14_y_ma03_oa_13():
    """Verifica progresión coherente en `patrones_algebra_y_funciones`:
    - MA04 OA 14 no contiene 'inecuación' ni '<' en sus variantes diagnósticas.
    - MA03 OA 13 no duplica 14 y 32 de MA05 OA 15 y usa enunciados distintos de menor ámbito."""
    pregs_ma04_14 = [p for p in BANCO_PREGUNTAS if p["oa"] == "MA04 OA 14"]
    pregs_ma03_13 = [p for p in BANCO_PREGUNTAS if p["oa"] == "MA03 OA 13"]
    pregs_ma05_15 = [p for p in BANCO_PREGUNTAS if p["oa"] == "MA05 OA 15"]

    assert len(pregs_ma04_14) >= 2
    assert len(pregs_ma03_13) >= 2
    assert len(pregs_ma05_15) >= 2

    for p in pregs_ma04_14:
        enunciado_lower = p["enunciado"].lower()
        assert "inecuación" not in enunciado_lower
        assert "inecuacion" not in enunciado_lower
        assert "<" not in p["enunciado"]

    enunciados_ma05_15 = {p["enunciado"] for p in pregs_ma05_15}
    max_num_ma05_15 = max(
        int(n) for p in pregs_ma05_15 for n in re.findall(r"\d+", p["enunciado"])
    )
    for p in pregs_ma03_13:
        assert p["enunciado"] not in enunciados_ma05_15
        numeros = [int(n) for n in re.findall(r"\d+", p["enunciado"])]
        assert numeros, f"MA03 OA 13 ({p['id']}) debe contener ámbito numérico"
        assert not (14 in numeros and 32 in numeros)
        assert max(numeros) < max_num_ma05_15


def test_descenso_agil_en_prerrequisitos_y_confirmacion_2_de_2_al_acertar(cliente_api):
    """En 6.º básico (max_preguntas=10), fallar 0/2 en MA05 OA 04 y luego fallar solo 1 pregunta
    (variante A) en MA04 OA 06 hace bajar de inmediato a MA03 OA 09; al acertar la variante A
    de MA03 OA 09, el motor sí presenta su variante B antes de marcarlo consolidado."""
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 10})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]
    assert estado["pregunta_actual"]["oa"] == "MA05 OA 04"

    # 1. Fallar 0/2 en el OA de ingreso MA05 OA 04 -> desciende a MA04 OA 06 (variante A)
    for _ in range(2):
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
        assert r_resp.status_code == 200
        estado = r_resp.json()
    assert estado["finalizada"] is False
    assert estado["pregunta_actual"]["oa"] == "MA04 OA 06"
    assert estado["pregunta_actual"]["variante"] == "A"

    # 2. Fallar solo 1 pregunta (variante A) en el prerrequisito MA04 OA 06 -> descenso ágil a MA03 OA 09
    r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "999999"})
    assert r_resp.status_code == 200
    estado = r_resp.json()
    assert estado["finalizada"] is False
    assert estado["pregunta_actual"]["oa"] == "MA03 OA 09"
    assert estado["pregunta_actual"]["variante"] == "A"

    # 3. Acertar variante A de MA03 OA 09 -> debe presentar variante B antes de consolidar
    pid_a = estado["pregunta_actual"]["pregunta_id"]
    resp_a = INDICE_PREGUNTAS[pid_a]["respuestas_validas"][0]
    r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp_a})
    assert r_resp.status_code == 200
    estado = r_resp.json()
    assert estado["finalizada"] is False
    assert estado["pregunta_actual"]["oa"] == "MA03 OA 09"
    assert estado["pregunta_actual"]["variante"] == "B"

    # 4. Acertar variante B de MA03 OA 09 -> consolida (2/2) y avanza fuera de MA03 OA 09
    pid_b = estado["pregunta_actual"]["pregunta_id"]
    resp_b = INDICE_PREGUNTAS[pid_b]["respuestas_validas"][0]
    r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp_b})
    assert r_resp.status_code == 200
    estado = r_resp.json()
    assert estado["finalizada"] is False
    assert estado["pregunta_actual"]["oa"] != "MA03 OA 09"


def test_ausencia_de_spoilers_en_ejemplos_de_formato_ma05_y_ma06():
    """Verifica que los ejemplos de formato en MA05 OA 08 (A), MA05 OA 10 (A/B) y
    MA06 OA 03 (A/B) no contienen ni revelan la respuesta correcta de la pregunta."""
    ids_objetivo = [
        "P-MA05-08-A",
        "P-MA05-10-A",
        "P-MA05-10-B",
        "P-MA06-03-A",
        "P-MA06-03-B",
    ]
    for pid in ids_objetivo:
        assert pid in INDICE_PREGUNTAS
        pregunta = INDICE_PREGUNTAS[pid]
        enunciado = pregunta["enunciado"]
        # Extraer el paréntesis de ejemplo/formato del enunciado
        coincidencias = re.findall(r"\([^)]*ejemplo[^)]*\)", enunciado, flags=re.IGNORECASE)
        assert coincidencias, f"{pid} debe mantener su guía de formato con ejemplo"
        bloque_ejemplo = " ".join(coincidencias).lower()
        assert pregunta["respuesta_modelo"].lower() not in bloque_ejemplo
        for resp_valida in pregunta["respuestas_validas"]:
            assert resp_valida.lower() not in bloque_ejemplo
            assert resp_valida.lower() not in enunciado.lower()


def test_explicacion_local_sin_sesion_y_rechazo_datos_personales(cliente_api):
    """POST /diagnosticos/explicacion-local funciona para archivos .json de otros PCs
    sin sesión en RAM y rechaza HTTP 422 si se intenta enviar algún dato personal."""
    r_ok = cliente_api.post(
        "/diagnosticos/explicacion-local",
        json={
            "curso": 5,
            "oa": "MA04 OA 18",
            "habilidad": "Representar",
            "dificultad_detectada": "Errores reiterados en traslación y reflexión.",
            "imagen_pizarra_base64": _PNG_1X1_DATA_URL,
        },
    )
    assert r_ok.status_code == 200
    datos = r_ok.json()
    assert datos["formato"] == "mini_plan"
    assert datos["tiene_pizarra"] is True
    assert datos["sin_respaldo"] is False
    assert len(datos["fuentes"]) >= 1
    assert "1. Diagnóstico de errores y análisis de pizarras" in datos["respuesta"]
    assert "2. Prioridades de nivelación curricular" in datos["respuesta"]
    assert "3. Acciones concretas para el aula" in datos["respuesta"]

    r_422 = cliente_api.post(
        "/diagnosticos/explicacion-local",
        json={
            "curso": 5,
            "oa": "MA04 OA 18",
            "habilidad": "Representar",
            "nombre": "Ana",
        },
    )
    assert r_422.status_code == 422


def test_explicacion_local_con_multiples_evidencias_y_pizarra_etiquetada(cliente_api):
    """POST /diagnosticos/explicacion-local recibe varias evidencias con error/'No sé'
    y asocia la pizarra únicamente a la pregunta que la tiene, rechazando campos extra."""
    r_ok = cliente_api.post(
        "/diagnosticos/explicacion-local",
        json={
            "curso": 5,
            "oa": "MA04 OA 18",
            "habilidad": "Representar",
            "dificultad_detectada": "Errores en división y omisión en traslación/reflexión.",
            "evidencias_errores": [
                {
                    "oa": "MA04 OA 06",
                    "variante": "B",
                    "enunciado": "Si se reparten 96 semillas en 3 maceteros, ¿cuántas van en cada uno?",
                    "respuesta_estudiante": "288",
                    "respuesta_esperada": "32",
                    "resultado": "Error",
                    "imagen_pizarra_base64": _PNG_1X1_DATA_URL,
                },
                {
                    "oa": "MA04 OA 18",
                    "variante": "A",
                    "enunciado": "Traslada el triángulo 4 unidades a la derecha.",
                    "respuesta_estudiante": "No sé",
                    "respuesta_esperada": "6",
                    "resultado": "No sé",
                    "imagen_pizarra_base64": None,
                },
            ],
        },
    )
    assert r_ok.status_code == 200
    datos = r_ok.json()
    assert datos["formato"] == "mini_plan"
    assert datos["tiene_pizarra"] is True
    assert datos["sin_respaldo"] is False
    assert len(datos["fuentes"]) >= 1
    assert "1. Diagnóstico de errores y análisis de pizarras" in datos["respuesta"]
    assert "MA04 OA 06" in datos["respuesta"]
    assert "MA04 OA 18" in datos["respuesta"]

    r_422_item = cliente_api.post(
        "/diagnosticos/explicacion-local",
        json={
            "curso": 5,
            "oa": "MA04 OA 18",
            "habilidad": "Representar",
            "evidencias_errores": [
                {
                    "oa": "MA04 OA 06",
                    "enunciado": "Repartir 96 en 3",
                    "resultado": "Error",
                    "nombre": "Ana",
                }
            ],
        },
    )
    assert r_422_item.status_code == 422


def test_interfaz_analisis_docente_y_renderizador_seguro():
    """Verifica el botón docente, el emparejamiento de evidencias y el renderizado seguro."""
    from pathlib import Path

    html = (Path(__file__).resolve().parent.parent / "interfaz" / "index.html").read_text(
        encoding="utf-8"
    )
    assert "Generar análisis pedagógico para el docente (Gemini + RAG)" in html
    assert "construirEvidenciasErroresParaDocente" in html
    assert "renderizarTextoAnalisisDocente" in html
    assert "obtenerDesarrolloParaExplicacion" not in html


def test_plan_nivelacion_grupal_parametrizable_y_validaciones(cliente_api):
    """POST /diagnosticos/plan-nivelacion genera plan con 3 hitos según horario y rechaza 422."""
    r_ok = cliente_api.post(
        "/diagnosticos/plan-nivelacion",
        json={
            "curso": 5,
            "total_estudiantes": 28,
            "semanas": 4,
            "clases_por_semana": 2,
            "minutos_por_clase": 60,
            "preguntas_diagnostico": 30,
            "oas_prioritarios": ["MA04 OA 06", "MA04 OA 18"],
            "resumen_familias": ["Sentido Numérico: 12/28 consolidado, 10 requiere apoyo"],
            "errores_frecuentes": ["Multiplica en lugar de dividir en reparto equitativo"],
            "agrupamientos_resumen": ["Apoyo focalizado en Sentido Numérico: 10 estudiante(s)"],
        },
    )
    assert r_ok.status_code == 200
    datos = r_ok.json()
    assert datos["formato"] == "plan_grupal"
    assert datos["sin_respaldo"] is False
    assert len(datos["fuentes"]) >= 1
    assert "Diagnóstico Inicial" in datos["respuesta"]
    assert "Diagnóstico Intermedio" in datos["respuesta"]
    assert "Diagnóstico Final" in datos["respuesta"]
    assert "60" in datos["respuesta"]
    assert "30" in datos["respuesta"]

    # Rechazo 422 por rangos inválidos y por campo personal prohibido (extra="forbid")
    for invalido in [
        {"curso": 5, "total_estudiantes": 20, "semanas": 20},
        {"curso": 5, "total_estudiantes": 20, "minutos_por_clase": 10},
        {"curso": 5, "total_estudiantes": 20, "nombre": "Ana"},
    ]:
        r_422 = cliente_api.post("/diagnosticos/plan-nivelacion", json=invalido)
        assert r_422.status_code == 422


def test_interfaz_controles_plan_nivelacion_grupal():
    """Verifica la presencia de los controles parametrizables del plan grupal en index.html."""
    from pathlib import Path

    html = (Path(__file__).resolve().parent.parent / "interfaz" / "index.html").read_text(
        encoding="utf-8"
    )
    for marcador in (
        'id="plan-semanas"',
        'id="plan-clases-semana"',
        'id="plan-minutos-clase"',
        'id="plan-preguntas-diagnostico"',
        'id="btn-plan-nivelacion"',
        "/api/diagnosticos/plan-nivelacion",
    ):
        assert marcador in html


def test_endpoint_grafo_visual_sigra(cliente_api):
    """GET /mapa-curricular/grafo expone 6 familias, 182 nodos y aristas con extremos válidos."""
    resp = cliente_api.get("/mapa-curricular/grafo")
    assert resp.status_code == 200
    datos = resp.json()

    familias = datos["familias"]
    nodos = datos["nodos"]
    aristas = datos["aristas"]

    assert len(familias) == 6
    assert len(nodos) == 182
    assert len(aristas) > 0

    codigos = {n["codigo"] for n in nodos}
    assert len(codigos) == 182
    for arista in aristas:
        assert arista["origen"] in codigos
        assert arista["destino"] in codigos


def test_interfaz_esfera_3d_presente():
    """Verifica la presencia de los controles y canvas del visor Esfera 3D en index.html."""
    from pathlib import Path

    html = (Path(__file__).resolve().parent.parent / "interfaz" / "index.html").read_text(
        encoding="utf-8"
    )
    for marcador in (
        'id="btn-toggle-esfera-3d"',
        'id="canvas-esfera-3d"',
        "/api/mapa-curricular/grafo",
        'id="esfera-filtro-familia"',
        'id="esfera-filtro-curso"',
        'id="esfera-resaltar-estudiante"',
        'id="ficha-nodo-esfera"',
    ):
        assert marcador in html



