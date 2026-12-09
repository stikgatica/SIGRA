"""Pruebas del mapa curricular (1.º-8.º), banco de preguntas y motor adaptativo."""

import pytest

from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.mapa_curricular import (
    MAPA_CURRICULAR,
    RUTAS_ENTRADA_POR_CURSO,
    verificar_grafo_sin_ciclos,
)
from sigra.motor_adaptativo import MotorDiagnosticoAdaptativo


def test_mapa_curricular_sin_ciclos_y_cobertura_completa_1_a_8():
    assert verificar_grafo_sin_ciclos() is True
    assert sorted(RUTAS_ENTRADA_POR_CURSO.keys()) == [1, 2, 3, 4, 5, 6, 7, 8]

    # Cada OA con banco diagnóstico (y las rutas de entrada) debe tener al menos 2 variantes.
    oas_con_banco = 0
    for codigo, ficha in MAPA_CURRICULAR.items():
        variantes = [p for p in BANCO_PREGUNTAS if p["oa"] == codigo]
        if ficha.get("tiene_banco_diagnostico"):
            assert len(variantes) >= 2, f"El OA {codigo} debe tener al menos 2 variantes."
            oas_con_banco += 1
        if ficha["curso"] >= 7:
            assert ficha["estado_validacion"] == "pendiente_revision_docente"
        else:
            assert ficha["estado_validacion"] == "fundamentado_bases_mineduc"

    assert oas_con_banco == 182
    for curso, oas_entrada in RUTAS_ENTRADA_POR_CURSO.items():
        for cod in oas_entrada:
            variantes = [p for p in BANCO_PREGUNTAS if p["oa"] == cod]
            assert len(variantes) >= 2, f"Ruta de entrada {curso} ({cod}) sin >=2 variantes."


def test_error_aislado_no_desciende_y_acierto_aislado_no_certifica_dominio():
    motor = MotorDiagnosticoAdaptativo()

    # Caso A: 1 error aislado en 6.º básico (MA05 OA 04) pide variante B del mismo OA.
    s1 = motor.iniciar_sesion(curso=6, max_preguntas=10)
    assert s1["pregunta_actual"]["oa"] == "MA05 OA 04"
    assert s1["pregunta_actual"]["variante"] == "A"

    p2 = motor.registrar_respuesta(s1["sesion_id"], "999999")
    assert p2["finalizada"] is False
    assert p2["pregunta_actual"]["oa"] == "MA05 OA 04"
    assert p2["pregunta_actual"]["variante"] == "B"

    # Caso B: 1 acierto + 1 error -> en_desarrollo_requiere_verificacion (no dominio).
    s2 = motor.iniciar_sesion(curso=2, max_preguntas=6, oas_iniciales=["MA01 OA 09"])
    id_a = s2["pregunta_actual"]["pregunta_id"]
    resp_correcta = INDICE_PREGUNTAS[id_a]["respuestas_validas"][0]
    tras_acierto = motor.registrar_respuesta(s2["sesion_id"], resp_correcta)
    assert tras_acierto["finalizada"] is False
    assert tras_acierto["pregunta_actual"]["variante"] == "B"

    tras_error = motor.registrar_respuesta(s2["sesion_id"], "9999")
    assert tras_error["finalizada"] is True
    oa_res = tras_error["resultado"]["oas_evaluados"][0]
    assert oa_res["estado"] == "en_desarrollo_requiere_verificacion"


def test_ruta_adaptativa_6to_basico_desciende_a_prerrequisitos_validados():
    """Reproduce una ruta diagnóstica de 6.º básico: falla MA05 OA 04 (0/2), desciende
    a su prerrequisito MA04 OA 06 y al fallarlo también desciende hacia su prerrequisito."""
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=6, max_preguntas=10)
    sid = est["sesion_id"]

    # Respuestas planificadas por OA: fallar MA05 OA 04 y su prerrequisito inmediato; acertar el resto.
    oas_que_falla = {"MA05 OA 04", "MA04 OA 06"}
    while not est["finalizada"]:
        p = est["pregunta_actual"]
        if p["oa"] in oas_que_falla:
            resp = "999999"
        else:
            resp = INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
        est = motor.registrar_respuesta(sid, resp)

    res = est["resultado"]
    assert res["estado_diagnostico"] == "completado_con_brechas"
    assert res["ruta_recorrida"][0] == "MA05 OA 04"
    assert "MA04 OA 06" in res["ruta_recorrida"]
    assert res["punto_partida_sugerido"] is not None
    assert "no constituye una calificación oficial" in res["nota_orientadora"].lower()


def test_evidencia_insuficiente_cuando_no_hay_segunda_variante_ni_prerrequisito():
    banco_incompleto = [
        {
            "id": "P-UNICA",
            "oa": "MA01 OA 06",
            "variante": "A",
            "enunciado": "Descompón 10 en 6 y ...",
            "respuestas_validas": ["4"],
            "respuesta_modelo": "4",
        }
    ]
    motor = MotorDiagnosticoAdaptativo(banco=banco_incompleto)
    est = motor.iniciar_sesion(curso=1, max_preguntas=6)
    est = motor.registrar_respuesta(est["sesion_id"], "4")
    assert est["finalizada"] is True
    assert est["resultado"]["estado_diagnostico"] == "evidencia_insuficiente"
    assert est["resultado"]["oas_evaluados"][0]["estado"] == "evidencia_insuficiente"


@pytest.mark.parametrize("curso", [1, 2, 3, 4, 5, 6, 7, 8])
def test_diagnostico_completo_por_api_para_cada_curso_1_a_8(cliente_api, curso):
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": curso, "max_preguntas": 6})
    assert r_ini.status_code == 200
    estado = r_ini.json()
    sid = estado["sesion_id"]

    pasos = 0
    while not estado["finalizada"]:
        p = estado["pregunta_actual"]
        resp_ok = INDICE_PREGUNTAS[p["pregunta_id"]]["respuestas_validas"][0]
        r_resp = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": resp_ok})
        assert r_resp.status_code == 200
        estado = r_resp.json()
        pasos += 1
        assert pasos <= 6

    r_res = cliente_api.get(f"/diagnosticos/{sid}/resultado")
    assert r_res.status_code == 200
    datos = r_res.json()
    assert datos["curso_evaluado"] == curso
    assert datos["finalizada"] is True
    assert len(datos["evidencias"]) == pasos


def test_explicacion_rag_post_diagnostico_con_fuentes_y_error_503_sin_clave(cliente_api, monkeypatch):
    r_ini = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "max_preguntas": 4})
    estado = r_ini.json()
    sid = estado["sesion_id"]
    while not estado["finalizada"]:
        estado = cliente_api.post(f"/diagnosticos/{sid}/responder", json={"respuesta": "0/0"}).json()

    # En modo simulado devuelve explicación con fuentes sin cambiar el diagnóstico.
    r_exp = cliente_api.post(f"/diagnosticos/{sid}/explicacion")
    assert r_exp.status_code == 200
    datos_exp = r_exp.json()
    assert datos_exp["modo"] == "simulado"
    assert len(datos_exp["fuentes"]) >= 1

    # En modo real sin clave devuelve 503 explícito sin simular.
    monkeypatch.setenv("SIGRA_MODO", "real")
    r_503 = cliente_api.post(f"/diagnosticos/{sid}/explicacion")
    assert r_503.status_code == 503
    assert r_503.json()["codigo"] == "motor_no_disponible"
