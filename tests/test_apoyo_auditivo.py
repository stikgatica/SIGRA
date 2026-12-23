"""Pruebas de Fase 2.1: apoyos auditivos inclusivos y verbalización matemática."""

from collections import Counter

from fastapi.testclient import TestClient

from interfaz.main import app as interfaz_app
from sigra.api import app as api_app
from sigra.apoyo_auditivo import (
    PREGUNTAS_SIN_APOYO_AUDITIVO,
    obtener_apoyo_auditivo_pregunta,
    verbalizar_enunciado_matematico,
)
from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.mapa_curricular import FAMILIAS_SIGRA

client_api = TestClient(api_app)
client_interfaz = TestClient(interfaz_app)

# 24 preguntas reales distribuidas en los 8 cursos (3 por curso) y 6 familias (4 por familia).
MUESTRA_24_AUDITIVO = [
    # Sentido Numérico (4): 1B, 2B, 3B, 7B
    "P-MA01-01-A", "P-MA02-09-A", "P-MA03-08-A", "P-MA07-01-A",
    # Racionales (4): 4B, 5B, 6B, 8B
    "P-MA04-12-A", "P-MA05-09-A", "P-MA06-06-A", "P-MA08-05-A",
    # Patrones y Álgebra (4): 1B, 2B, 7B, 8B
    "P-MA01-12-A", "P-MA02-13-A", "P-MA07-09-A", "P-MA08-08-A",
    # Espacio y Formas (4): 3B, 4B, 5B, 8B
    "P-MA03-14-A", "P-MA04-18-A", "P-MA05-16-A", "P-MA08-12-A",
    # Magnitudes (4): 3B, 4B, 6B, 7B
    "P-MA03-21-A", "P-MA04-20-A", "P-MA06-19-A", "P-MA07-11-A",
    # Datos (4): 1B, 2B, 5B, 6B
    "P-MA01-19-A", "P-MA02-22-A", "P-MA05-27-A", "P-MA06-24-A",
]


def test_verbalizacion_ejemplos_matematicos_clave():
    casos = [
        ("3 + 5", "3 más 5"),
        ("8 − 2", "8 menos 2"),
        ("3/4", "3 cuartos"),
        ("2,5", "2 coma 5"),
        ("25%", "25 por ciento"),
        ("5²", "5 al cuadrado"),
        ("3x + 2", "3 equis más 2"),
        ("$500", "500 pesos"),
        ("$20 000", "20000 pesos"),
        ("√50", "raíz cuadrada de 50"),
        ("1 2/3", "1 entero y 2 tercios"),
        ("4:30 P.M.", "4 con 30 de la tarde"),
        ("19:15", "19 horas con 15 minutos"),
        ("f(x) = 4x", "efe de equis es igual a 4 equis"),
        ("<b>3 + 5</b> y $$\\frac{3}{4}$$", "3 más 5 y 3 cuartos"),
    ]
    for entrada, esperado in casos:
        res = verbalizar_enunciado_matematico(entrada)
        assert res["ok"] is True, res
        assert esperado in res["texto_verbalizado"], f"Entrada '{entrada}' -> '{res['texto_verbalizado']}'"


def test_muestra_24_preguntas_reales_cubre_8_cursos_y_6_familias():
    assert len(MUESTRA_24_AUDITIVO) == 24
    familias = Counter()
    cursos = Counter()

    for pid in MUESTRA_24_AUDITIVO:
        assert pid in INDICE_PREGUNTAS
        preg = INDICE_PREGUNTAS[pid]
        familias[preg["familia_principal"]] += 1
        cursos[preg["curso_oa"]] += 1

        res = obtener_apoyo_auditivo_pregunta(pid)
        assert res["disponible"] is True
        assert res["habilitado"] is True
        assert len(res["texto_verbalizado"]) > 10
        assert "<" not in res["texto_verbalizado"]
        assert ">" not in res["texto_verbalizado"]
        assert "||" not in res["texto_verbalizado"]

    assert set(familias.keys()) == set(FAMILIAS_SIGRA.keys())
    assert all(c == 4 for c in familias.values()), dict(familias)
    assert set(cursos.keys()) == {1, 2, 3, 4, 5, 6, 7, 8}
    assert all(c == 3 for c in cursos.values()), dict(cursos)


def test_cobertura_total_364_y_restricciones_pedagogicas_auditivas():
    habilitadas = 0
    deshabilitadas = 0
    for preg in BANCO_PREGUNTAS:
        res = obtener_apoyo_auditivo_pregunta(preg["id"])
        assert res["disponible"] is True
        if preg["id"] in PREGUNTAS_SIN_APOYO_AUDITIVO:
            assert res["habilitado"] is False
            assert res["texto_verbalizado"] == ""
            assert res["motivo_restriccion"]
            deshabilitadas += 1
        else:
            assert res["habilitado"] is True, f"Falló verbalización en {preg['id']}: {res}"
            assert res["texto_verbalizado"]
            habilitadas += 1

    assert deshabilitadas == 5
    assert habilitadas == 359


def test_endpoint_api_auditivo_y_reutilizacion_en_interfaz_y_panel_docente():
    # Pregunta habilitada:
    r_ok = client_api.get("/apoyos/P-MA08-05-A/auditivo")
    assert r_ok.status_code == 200
    body = r_ok.json()
    assert body["habilitado"] is True
    assert "20000 pesos" in body["texto_verbalizado"]
    assert "15 por ciento" in body["texto_verbalizado"]
    # Nunca entrega campos de respuesta ni pista.
    assert "respuesta_esperada" not in body
    assert "pista" not in body

    # Pregunta restringida por pertinencia pedagógica (valor posicional):
    r_rest = client_api.get("/apoyos/P-MA03-05-A/auditivo")
    assert r_rest.status_code == 200
    body_r = r_rest.json()
    assert body_r["habilitado"] is False
    assert body_r["texto_verbalizado"] == ""
    assert body_r["motivo_restriccion"]

    # Catálogo docente incluye apoyo_auditivo en todas las preguntas:
    r_doc = client_api.get("/docente/banco-apoyos")
    assert r_doc.status_code == 200
    p_doc = next(p for p in r_doc.json()["preguntas"] if p["pregunta_id"] == "P-MA03-05-A")
    assert p_doc["apoyo_auditivo"]["habilitado"] is False

    # Script JS servido y reutilizado tanto en evaluación como en Panel Docente:
    r_js = client_interfaz.get("/apoyo_auditivo.js")
    assert r_js.status_code == 200
    assert "speechSynthesis" in r_js.text
    assert "es-cl" in r_js.text

    r_html = client_interfaz.get("/")
    assert r_html.status_code == 200
    assert "/apoyo_auditivo.js" in r_html.text
    assert 'id="control-audio-evaluacion"' in r_html.text
    assert 'id="control-audio-docente"' in r_html.text
    assert r_html.text.count("SigraApoyoAuditivo.crearControlAuditivo") >= 2
