"""Matriz de escenarios del Bloque 42: válidos, inválidos, borde y detección de defecto."""

from sigra.motor import MENSAJE_SIN_RESPALDO, MotorSIGRA


def test_e01_valido_fracciones_con_fuente(cliente_api):
    """E01 (Válido): pregunta matemática cubierta devuelve explicación y fuente verificable."""
    resp = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Cómo obtengo fracciones equivalentes a 2/3?", "curso": 5, "k": 3},
    )
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["sin_respaldo"] is False
    assert "fracciones_equivalentes.md" in datos["fuentes"]
    assert datos["nivel_explicacion"] == "intermedio (5.º a 6.º básico)"


def test_e02_valido_ecuaciones_modo_pista_curso_avanzado(cliente_api):
    """E02 (Válido): formato pista en 8.º básico adapta el estilo y cita ecuaciones."""
    resp = cliente_api.post(
        "/consultas",
        json={
            "pregunta": "¿Cómo despejo x en una ecuación de primer grado?",
            "curso": 8,
            "formato": "pista",
        },
    )
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["formato"] == "pista"
    assert datos["nivel_explicacion"] == "avanzado (7.º a 8.º básico)"
    assert "ecuaciones_primer_grado.md" in datos["fuentes"]
    assert "Pista:" in datos["respuesta"]


def test_e03_borde_fuera_de_corpus_se_abstiene(cliente_api):
    """E03 (Borde): pregunta fuera del dominio matemático responde con abstención honesta."""
    resp = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿En qué año ocurrió la Revolución Francesa?", "curso": 6},
    )
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["sin_respaldo"] is True
    assert datos["fuentes"] == []
    assert datos["respuesta"] == MENSAJE_SIN_RESPALDO


def test_e04_borde_longitudes_extremas_permitidas(cliente_api):
    """E04 (Borde): longitudes exactamente en los límites 3 y 500 caracteres son aceptadas."""
    r_min = cliente_api.post("/consultas", json={"pregunta": "2+2", "curso": 1})
    assert r_min.status_code == 200

    pregunta_500 = ("¿Cómo calculo el perímetro de un rectángulo? " * 15)[:500]
    r_max = cliente_api.post("/consultas", json={"pregunta": pregunta_500, "curso": 4})
    assert r_max.status_code == 200


def test_e05_invalido_falta_campo_obligatorio(cliente_api):
    """E05 (Inválido): omitir 'curso' o 'pregunta' devuelve 422 entrada_invalida."""
    r_sin_curso = cliente_api.post("/consultas", json={"pregunta": "¿Qué es el promedio?"})
    assert r_sin_curso.status_code == 422
    assert r_sin_curso.json()["codigo"] == "entrada_invalida"

    r_sin_pregunta = cliente_api.post("/consultas", json={"curso": 5})
    assert r_sin_pregunta.status_code == 422
    assert r_sin_pregunta.json()["codigo"] == "entrada_invalida"


def test_e06_invalido_rangos_fuera_de_contrato(cliente_api):
    """E06 (Inválido): curso fuera de 1..8, k fuera de 1..5 o pregunta > 500 chars fallan con 422."""
    for payload in [
        {"pregunta": "¿Qué es el área?", "curso": 0},
        {"pregunta": "¿Qué es el área?", "curso": 9},
        {"pregunta": "¿Qué es el área?", "curso": 4, "k": 6},
        {"pregunta": "a" * 501, "curso": 4},
    ]:
        resp = cliente_api.post("/consultas", json=payload)
        assert resp.status_code == 422
        assert resp.json()["codigo"] == "entrada_invalida"


def test_e07_borde_modo_real_sin_credencial_no_simula(cliente_api, monkeypatch):
    """E07 (Borde operativo): en modo real sin clave responde 503 sin simular."""
    monkeypatch.setenv("SIGRA_MODO", "real")
    resp = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Qué es el porcentaje?", "curso": 7},
    )
    assert resp.status_code == 503
    assert resp.json()["codigo"] == "motor_no_disponible"


def test_e08_deteccion_de_defecto_en_citas_inventadas():
    """E08 (Detección de defecto): verifica que el motor rechaza una cita [9] inexistente."""
    def recuperador(_p, _k):
        return [{"fuente": "promedio_aritmetico.md", "contenido": "Promedio = suma / cantidad."}]

    def llm_defectuoso(_sys, _usr):
        return "El promedio es la suma dividida por la cantidad [9].", None

    motor = MotorSIGRA(recuperador_custom=recuperador, invocador_llm_custom=llm_defectuoso)
    res = motor.consultar("¿Cómo calculo el promedio?", curso=6, modo_forzado="real")
    assert res["sin_respaldo"] is True
    assert res["fuentes"] == []
    assert res["respuesta"] == MENSAJE_SIN_RESPALDO
