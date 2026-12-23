"""Pruebas de Fase 2.2: apoyos comunicativos y segmentación de instrucciones."""

from collections import Counter

from fastapi.testclient import TestClient

from interfaz.main import app as interfaz_app
from sigra.api import app as api_app
from sigra.apoyo_segmentacion import (
    CATALOGO_SEGMENTACION,
    listar_segmentaciones_disponibles,
    obtener_segmentacion_pregunta,
    validar_catalogo_segmentacion,
)
from sigra.banco_preguntas import INDICE_PREGUNTAS
from sigra.mapa_curricular import FAMILIAS_SIGRA

client_api = TestClient(api_app)
client_interfaz = TestClient(interfaz_app)


def test_catalogo_segmentacion_tiene_168_preguntas_curadas():
    assert len(CATALOGO_SEGMENTACION) == 168
    familias = Counter()
    cursos = Counter()

    for pid in CATALOGO_SEGMENTACION:
        assert pid in INDICE_PREGUNTAS
        preg = INDICE_PREGUNTAS[pid]
        familias[preg["familia_principal"]] += 1
        cursos[preg["curso_oa"]] += 1

    assert set(familias.keys()) == set(FAMILIAS_SIGRA.keys())
    assert all(c >= 12 for c in familias.values()), dict(familias)
    assert set(cursos.keys()) == {1, 2, 3, 4, 5, 6, 7, 8}


def test_validacion_integridad_enunciado_datos_y_verbalizacion():
    errores = validar_catalogo_segmentacion()
    assert errores == [], f"Errores en segmentación: {errores}"
    todas = listar_segmentaciones_disponibles()
    assert len(todas) == 168
    for pid, seg in todas.items():
        assert seg["pregunta_id"] == pid
        assert all(s["texto_verbalizado"] for s in seg["segmentos"])


def test_api_segmentacion_y_reutilizacion_en_interfaz_y_panel_docente():
    # Pregunta segmentada:
    r_ok = client_api.get("/apoyos/P-MA04-25-A/segmentacion")
    assert r_ok.status_code == 200
    body = r_ok.json()
    assert body["disponible"] is True
    assert len(body["segmentacion"]["segmentos"]) == 3
    assert all(s["texto_verbalizado"] for s in body["segmentacion"]["segmentos"])

    # Pregunta breve no segmentada ("Calcula: 7 × 6 ="):
    r_no = client_api.get("/apoyos/P-MA03-08-A/segmentacion")
    assert r_no.status_code == 200
    assert r_no.json() == {"disponible": False, "segmentacion": None}

    # Catálogo docente incluye apoyo_segmentacion:
    r_doc = client_api.get("/docente/banco-apoyos")
    assert r_doc.status_code == 200
    p_doc = next(p for p in r_doc.json()["preguntas"] if p["pregunta_id"] == "P-MA04-25-A")
    assert p_doc["apoyo_segmentacion"] is not None
    assert len(p_doc["apoyo_segmentacion"]["segmentos"]) == 3

    # Script JS y reutilización compartida en estudiante y Panel Docente:
    r_js = client_interfaz.get("/apoyo_segmentacion.js")
    assert r_js.status_code == 200
    assert "Leer por partes" in r_js.text
    assert "Ver enunciado completo" in r_js.text
    assert "SigraApoyoAuditivo" in r_js.text

    r_html = client_interfaz.get("/")
    assert r_html.status_code == 200
    assert "/apoyo_segmentacion.js" in r_html.text
    assert 'id="control-segmentacion-evaluacion"' in r_html.text
    assert 'id="control-segmentacion-docente"' in r_html.text
    assert r_html.text.count("SigraApoyoSegmentacion.crearControlSegmentacion") >= 2
