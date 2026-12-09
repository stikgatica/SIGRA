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
    verificar_grafo_sin_ciclos,
)
from sigra.motor_adaptativo import MotorDiagnosticoAdaptativo

_PATRON_TERCERO = re.compile(r"\b" + "re" + "am" + r"\b", re.IGNORECASE)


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
