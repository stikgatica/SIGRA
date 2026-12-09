"""Pruebas integrales de progresión curricular (1.º-8.º), retorno adaptativo y RAG por nivel."""

import pytest

from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.mapa_curricular import MAPA_CURRICULAR, verificar_grafo_sin_ciclos
from sigra.motor import MotorSIGRA
from sigra.motor_adaptativo import MotorDiagnosticoAdaptativo
from sigra.rag import recuperar_simulado


def test_integridad_global_oas_sin_ciclos_ni_referencias_rotas():
    assert len(MAPA_CURRICULAR) == 182
    assert len(BANCO_PREGUNTAS) >= 364
    assert verificar_grafo_sin_ciclos() is True

    for cod, oa in MAPA_CURRICULAR.items():
        for campo in (
            "oa_previos_indispensables",
            "prerrequisitos_directos",
            "prerrequisitos_indirectos",
            "oa_retroceso_alternativos",
            "oa_avance",
            "oa_posteriores",
        ):
            for ref in oa.get(campo, []):
                assert ref in MAPA_CURRICULAR, f"{cod}.{campo} referencia OA inexistente: {ref}"


def test_error_aislado_entrega_pista_y_tipo_error_sin_bajar_nivel():
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=6, max_preguntas=10, oas_iniciales=["MA05 OA 09"])
    r1 = motor.registrar_respuesta(est["sesion_id"], "999/999")

    assert r1["finalizada"] is False
    assert r1["curso_evaluado"] == 6
    assert r1["nivel_contenido_actual"] == 5
    assert r1["pregunta_actual"]["oa"] == "MA05 OA 09"
    assert r1["pregunta_actual"]["variante"] == "B"
    assert r1["ultima_evaluacion"]["pista"]
    assert r1["ultima_evaluacion"]["tipo_error"]


def test_retroceso_mismo_nivel_recuperacion_y_regreso_al_oa_original():
    """Falla MA04 OA 07 (0/2) -> retrocede a MA04 OA 05 (mismo nivel 4.º) ->
    recupera MA04 OA 05 (2/2) -> regresa a MA04 OA 07 (retorno) y logra recuperarlo."""
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=4, max_preguntas=10, oas_iniciales=["MA04 OA 07"])
    sid = est["sesion_id"]

    # 1. Falla las dos variantes diagnósticas de MA04 OA 07.
    est = motor.registrar_respuesta(sid, "999999")
    est = motor.registrar_respuesta(sid, "999999")
    assert est["pregunta_actual"]["oa"] == "MA04 OA 05"
    assert est["curso_evaluado"] == 4
    assert est["nivel_contenido_actual"] == 4

    # 2. Recupera MA04 OA 05 con 2 aciertos.
    for _ in range(2):
        pid = est["pregunta_actual"]["pregunta_id"]
        resp_ok = INDICE_PREGUNTAS[pid]["respuestas_validas"][0]
        est = motor.registrar_respuesta(sid, resp_ok)

    # 3. Debe avanzar progresivamente de regreso a MA04 OA 07 (verificación de retorno).
    assert est["pregunta_actual"]["oa"] == "MA04 OA 07"
    assert est["pregunta_actual"]["es_retorno_reforzamiento"] is True
    ej = MAPA_CURRICULAR["MA04 OA 07"]["ejercicios_reforzamiento"][0]
    ej_resp = (ej.get("respuestas_validas") or [ej.get("respuesta_modelo") or ej.get("respuesta")])[0]
    est = motor.registrar_respuesta(sid, str(ej_resp))

    res = motor.construir_resultado(sid)
    estados = {item["oa"]: item["estado"] for item in res["oas_evaluados"]}
    assert estados["MA04 OA 05"] == "recuperado_en_reforzamiento"
    assert estados["MA04 OA 07"] == "recuperado_tras_reforzamiento"
    assert "MA04 OA 07 (retorno)" in res["ruta_recorrida"]


def test_retroceso_curso_anterior_mantiene_curso_estudiante_separado():
    """Un estudiante de 8.º básico que falla MA07 OA 01 retrocede a un curso anterior
    sin modificar nunca su curso_evaluado == 8."""
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=8, max_preguntas=8, oas_iniciales=["MA07 OA 01"])
    sid = est["sesion_id"]

    est = motor.registrar_respuesta(sid, "999999")
    est = motor.registrar_respuesta(sid, "999999")

    assert est["curso_evaluado"] == 8
    assert est["nivel_contenido_actual"] < 7
    assert est["pregunta_actual"]["oa"] == "MA04 OA 03"


def test_ausencia_de_conocimientos_previos_adicionales_cierra_sin_ciclos():
    """Al fallar reiteradamente en un nodo base sin previos (MA01 OA 01), no entra en ciclo."""
    motor = MotorDiagnosticoAdaptativo()
    est = motor.iniciar_sesion(curso=1, max_preguntas=6, oas_iniciales=["MA01 OA 01"])
    sid = est["sesion_id"]

    est = motor.registrar_respuesta(sid, "999")
    est = motor.registrar_respuesta(sid, "999")

    assert est["finalizada"] is True
    assert est["resultado"]["estado_diagnostico"] == "completado_con_brechas"
    assert est["resultado"]["punto_partida_sugerido"]["oa"] == "MA01 OA 01"
    assert len(est["resultado"]["punto_partida_sugerido"]["ejercicios_reforzamiento"]) >= 2


@pytest.mark.parametrize(
    ("curso", "oa", "consulta"),
    [
        (1, "MA01 OA 06", "¿Cómo componer y descomponer números del 0 al 20?"),
        (2, "MA02 OA 11", "¿Cómo explicar la multiplicación como suma iterada?"),
        (3, "MA03 OA 21", "¿Cómo calcular el perímetro de un rectángulo?"),
        (4, "MA04 OA 23", "¿Cómo explicar el área de un cuadrado y rectángulo?"),
        (5, "MA05 OA 07", "¿Cómo obtener fracciones equivalentes amplificando y simplificando?"),
        (6, "MA06 OA 04", "¿Cómo relacionar porcentajes con fracciones y decimales?"),
        (7, "MA07 OA 01", "¿Cómo sumar y restar números enteros en la recta numérica?"),
        (8, "MA08 OA 12", "¿Cómo explicar y aplicar el teorema de Pitágoras?"),
    ],
)
def test_rag_recupera_y_responde_con_metadatos_para_los_ocho_niveles(curso, oa, consulta):
    fragmentos = recuperar_simulado(consulta, k=3, curso=curso, oa=oa)
    assert fragmentos, f"No se recuperaron fragmentos RAG para curso {curso} ({oa})"
    fuentes = [f["fuente"] for f in fragmentos]
    assert f"niveles/nivel_{curso}_basico.md" in fuentes

    motor_rag = MotorSIGRA()
    res = motor_rag.consultar(consulta, curso=curso, k=3, modo_forzado="simulado", oa=oa)
    assert res["sin_respaldo"] is False
    assert f"niveles/nivel_{curso}_basico.md" in res["fuentes"]
