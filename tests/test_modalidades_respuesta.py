"""Pruebas de validación y regresión para las modalidades alternativas de respuesta (Fase 2.3)."""

from pathlib import Path

from fastapi.testclient import TestClient

from interfaz.main import app as interfaz_app
from sigra.api import app as api_app
from sigra.banco_preguntas import INDICE_PREGUNTAS, evaluar_respuesta
from sigra.mapa_curricular import MAPA_CURRICULAR
from sigra.modalidades_respuesta import (
    CATALOGO_MODALIDADES,
    MODALIDADES_VALIDAS,
    PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA,
    obtener_modalidades_pregunta,
    validar_catalogo_modalidades,
)
from sigra.motor_adaptativo import MotorDiagnosticoAdaptativo

client_api = TestClient(api_app)
client_interfaz = TestClient(interfaz_app)
RAIZ = Path(__file__).resolve().parent.parent


def test_piloto_tiene_24_preguntas_validas_y_cobertura_amplia():
    assert len(CATALOGO_MODALIDADES) == 355
    assert len(PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA) == 9
    assert len(CATALOGO_MODALIDADES) + len(PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA) == len(INDICE_PREGUNTAS)
    assert set(CATALOGO_MODALIDADES.keys()).isdisjoint(set(PREGUNTAS_SIN_MODALIDAD_ALTERNATIVA.keys()))
    assert validar_catalogo_modalidades() == []

    cursos = set()
    familias = set()
    tipos_usados = set()
    for pid, reg in CATALOGO_MODALIDADES.items():
        assert pid in INDICE_PREGUNTAS
        preg = INDICE_PREGUNTAS[pid]
        cursos.add(preg["curso_oa"])
        familias.add(MAPA_CURRICULAR[preg["oa"]]["familia_principal"])
        for mod in reg["modalidades"]:
            assert mod["tipo"] in MODALIDADES_VALIDAS
            tipos_usados.add(mod["tipo"])

    assert cursos == {1, 2, 3, 4, 5, 6, 7, 8}
    assert len(familias) == 6
    assert tipos_usados == MODALIDADES_VALIDAS


def test_equivalencia_matematica_con_evaluar_respuesta_original():
    """Respuestas producidas por las 4 modalidades deben evaluarse igual que la entrada escrita."""
    casos = [
        # Teclado matemático (cero, decimal, porcentaje, negativo, potencia, par ordenado)
        ("P-MA04-04-A", "0", True),
        ("P-MA04-12-A", "1,65", True),
        ("P-MA05-16-A", "(5, 2)", True),
        ("P-MA06-04-A", "25%", True),
        ("P-MA07-01-A", "13", True),
        ("P-MA07-01-B", "-8", True),
        ("P-MA07-14-A", "(3, -1)", True),
        ("P-MA08-03-A", "2^5", True),
        ("P-MA08-08-A", "9", True),
        # Selección de representaciones (opciones explícitas del enunciado)
        ("P-MA01-05-A", "10", True),
        ("P-MA02-13-A", "<", True),
        ("P-MA05-21-A", "B", True),
        ("P-MA05-24-A", "imposible", True),
        ("P-MA06-12-A", "isósceles", True),
        ("P-MA08-16-A", "eje truncado", True),
        # Construcción manipulativa (fichas, bloques D/U, barra fraccionaria)
        ("P-MA01-06-A", "3", True),
        ("P-MA01-08-A", "18", True),
        ("P-MA01-12-A", "3", True),
        ("P-MA02-09-A", "59", True),
        ("P-MA03-11-A", "1/4", True),
        ("P-MA04-08-A", "5/8", True),
        # Ordenamiento interactivo (primero, extremos, centro/mediana)
        ("P-MA01-04-B", "7", True),
        ("P-MA03-24-B", "3 y 11", True),
        ("P-MA07-16-B", "7", True),
        # Sublote 2 — barra fraccionaria en operaciones (incluye equivalentes)
        ("P-MA04-09-A", "5/8", True),
        ("P-MA04-09-B", "3/6", True),
        ("P-MA04-09-B", "1/2", True),
        ("P-MA05-09-A", "3/4", True),
        ("P-MA05-13-A", "4/6", True),
        ("P-MA05-13-A", "2/3", True),
        # Sublote 2 — fichas y bloques en operaciones/diferencias
        ("P-MA01-12-B", "4", True),
        ("P-MA01-20-A", "3", True),
        ("P-MA01-09-A", "12", True),
        ("P-MA02-10-B", "15", True),
        # Sublote 2 — ordenamiento, selección explícita y teclado matemático
        ("P-MA03-03-B", "608", True),
        ("P-MA01-15-A", "curva", True),
        ("P-MA02-16-B", "paralelepípedo", True),
        ("P-MA02-19-A", "cm", True),
        ("P-MA03-17-A", "rotación", True),
        ("P-MA04-17-A", "A", True),
        ("P-MA05-17-A", "perpendiculares", True),
        ("P-MA05-24-B", "poco posible", True),
        ("P-MA06-15-A", "obtuso", True),
        ("P-MA07-17-B", "mediana", True),
        ("P-MA05-16-B", "(1, 4)", True),
        ("P-MA06-04-B", "50%", True),
        ("P-MA06-06-A", "2 1/2", True),
        ("P-MA06-08-A", "3/4", True),
        ("P-MA08-13-B", "(-2, -5)", True),
        ("P-MA08-14-A", "(4, -3)", True),
        # Respuestas incorrectas siguen marcándose incorrectas
        ("P-MA07-01-B", "8", False),
        ("P-MA03-11-A", "2/4", False),
        ("P-MA03-24-B", "9 y 8", False),
    ]
    for pid, respuesta, esperado in casos:
        preg = INDICE_PREGUNTAS[pid]
        es_correcta = evaluar_respuesta(preg, respuesta)
        assert es_correcta is esperado, f"Fallo en {pid} con '{respuesta}'"


def test_progresion_adaptativa_identica_con_respuesta_equivalente():
    """Dos sesiones con la misma respuesta (escrita vs construida) producen idéntico resultado."""
    m1 = MotorDiagnosticoAdaptativo()
    m2 = MotorDiagnosticoAdaptativo()
    s1 = m1.iniciar_sesion(curso=1, max_preguntas=6)
    s2 = m2.iniciar_sesion(curso=1, max_preguntas=6)

    while s1.get("pregunta_actual") is not None:
        p1 = s1["pregunta_actual"]
        p2 = s2["pregunta_actual"]
        assert p1["pregunta_id"] == p2["pregunta_id"]
        resp_escrita = INDICE_PREGUNTAS[p1["pregunta_id"]]["respuesta_modelo"]
        resp_modalidad = str(resp_escrita)
        s1 = m1.registrar_respuesta(s1["sesion_id"], resp_escrita)
        s2 = m2.registrar_respuesta(s2["sesion_id"], resp_modalidad)

    r1 = m1.construir_resultado(s1["sesion_id"])
    r2 = m2.construir_resultado(s2["sesion_id"])
    assert r1["diagnostico_cognitivo"] == r2["diagnostico_cognitivo"]
    assert r1["ruta_recorrida"] == r2["ruta_recorrida"]
    assert r1["rutas_reforzamiento_sugeridas"] == r2["rutas_reforzamiento_sugeridas"]


def test_endpoints_modalidades_y_docente():
    r_ok = client_api.get("/apoyos/P-MA07-01-A/modalidades-respuesta")
    assert r_ok.status_code == 200
    datos = r_ok.json()
    assert datos["disponible"] is True
    assert datos["modalidades"]["pregunta_id"] == "P-MA07-01-A"
    assert datos["modalidades"]["modalidades"][0]["tipo"] == "teclado_matematico"

    r_no = client_api.get("/apoyos/P-MA01-14-A/modalidades-respuesta")
    assert r_no.status_code == 200
    assert r_no.json() == {"disponible": False, "modalidades": None}

    # Panel Docente incluye modalidades_respuesta en el catálogo de revisión sin crear sesiones
    r_doc = client_api.get("/docente/banco-apoyos")
    assert r_doc.status_code == 200
    pregs = r_doc.json()["preguntas"]
    con_mod = [p for p in pregs if p.get("modalidades_respuesta")]
    assert len(con_mod) == 355

    # El script JS se sirve correctamente
    r_js = client_interfaz.get("/modalidades_respuesta.js")
    assert r_js.status_code == 200
    assert "SigraModalidadesRespuesta" in r_js.text


def test_reutilizacion_en_interfaz_sin_autoenvio():
    html = (RAIZ / "interfaz" / "index.html").read_text(encoding="utf-8")
    js = (RAIZ / "interfaz" / "modalidades_respuesta.js").read_text(encoding="utf-8")

    # Mismo componente usado en evaluación estudiantil y Panel Docente
    assert html.count("SigraModalidadesRespuesta.crearControlModalidades") == 2
    assert 'id="control-modalidades-evaluacion"' in html
    assert 'id="control-modalidades-docente"' in html
    assert "Otra forma de responder" in js
    # Nunca hace form.submit() ni fetch() de envío
    assert ".submit(" not in js
    assert "requestSubmit" not in js
    assert "fetch(" not in js


def test_resguardo_validez_sin_calco_simbolico():
    """Preguntas que evalúan composición o escritura simbólica directa no usan construcción manipulativa."""
    for pid in (
        "P-MA01-03-A",
        "P-MA01-03-B",
        "P-MA01-08-A",
        "P-MA01-08-B",
        "P-MA02-02-A",
        "P-MA02-02-B",
        "P-MA02-05-A",
        "P-MA02-07-A",
        "P-MA02-07-B",
        "P-MA03-11-A",
        "P-MA04-08-A",
        "P-MA04-10-A",
    ):
        datos = obtener_modalidades_pregunta(pid)
        assert datos is not None
        tipos = [m["tipo"] for m in datos["modalidades"]]
        assert tipos == ["teclado_matematico"], f"{pid} no debe incluir construcción manipulativa"


def test_todas_las_modalidades_del_catalogo_tienen_respuesta_valida_equivalente():
    """Verifica que las 144 preguntas del catálogo acepten su respuesta esperada en evaluar_respuesta."""
    for pid, reg in CATALOGO_MODALIDADES.items():
        preg = INDICE_PREGUNTAS[pid]
        valida = preg["respuestas_validas"][0]
        assert evaluar_respuesta(preg, valida) is True, f"Fallo en {pid} con '{valida}'"


