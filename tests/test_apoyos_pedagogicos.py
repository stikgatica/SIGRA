"""Pruebas de los apoyos pedagógicos inclusivos (Fase 1.1 + Fase 1.2) y revisión docente."""

from collections import Counter

from fastapi.testclient import TestClient

from interfaz import main as interfaz_main
from sigra.api import app as api_app
from sigra.apoyos_pedagogicos import (
    CATALOGO_APOYOS,
    ESTADOS_REVISION_VALIDOS,
    PREGUNTAS_SIN_APOYO,
    TIPOS_COMPONENTE_VALIDOS,
    construir_catalogo_revision_docente,
    listar_apoyos_disponibles,
    obtener_apoyo_pregunta,
    obtener_resumen_cobertura,
    validar_catalogo_apoyos,
)
from sigra.banco_preguntas import BANCO_PREGUNTAS, INDICE_PREGUNTAS
from sigra.mapa_curricular import FAMILIAS_SIGRA, MAPA_CURRICULAR

client_api = TestClient(api_app)
client_interfaz = TestClient(interfaz_main.app)

PILOTO_24_IDS = {
    "P-MA01-01-A", "P-MA02-09-A", "P-MA03-08-A", "P-MA07-01-A",
    "P-MA04-08-A", "P-MA05-09-A", "P-MA06-04-A", "P-MA07-03-A",
    "P-MA01-12-A", "P-MA02-12-A", "P-MA04-13-A", "P-MA08-08-A",
    "P-MA03-14-A", "P-MA04-18-A", "P-MA05-16-A", "P-MA08-12-A",
    "P-MA03-21-A", "P-MA05-22-A", "P-MA06-17-A", "P-MA07-13-A",
    "P-MA01-20-A", "P-MA02-22-A", "P-MA06-24-A", "P-MA08-17-A",
}


def test_cobertura_completa_364_preguntas_conservando_piloto():
    # Los 24 apoyos del piloto siguen presentes e intactos.
    assert PILOTO_24_IDS.issubset(CATALOGO_APOYOS.keys())

    # Cobertura completa del banco (364 preguntas): 308 implementados + 56 no requieren apoyo.
    assert len(CATALOGO_APOYOS) == 308
    assert len(PREGUNTAS_SIN_APOYO) == 56

    revisadas = set(CATALOGO_APOYOS.keys()) | set(PREGUNTAS_SIN_APOYO.keys())
    assert revisadas == set(INDICE_PREGUNTAS.keys())
    assert len(revisadas) == 364

    familias = Counter()
    cursos = Counter()
    habilidades = set()
    for pid in revisadas:
        preg = INDICE_PREGUNTAS[pid]
        familias[preg["familia_principal"]] += 1
        cursos[preg["curso_oa"]] += 1
        habilidades.add(MAPA_CURRICULAR[preg["oa"]]["habilidad"])

    assert set(familias.keys()) == set(FAMILIAS_SIGRA.keys())
    assert set(cursos.keys()) == {1, 2, 3, 4, 5, 6, 7, 8}
    assert len(habilidades) >= 4


def test_validacion_integridad_y_no_filtracion_de_respuestas():
    errores = validar_catalogo_apoyos()
    assert errores == [], f"Errores en catálogo de apoyos: {errores}"


def test_ningun_apoyo_se_marca_automaticamente_como_revisado():
    resumen = obtener_resumen_cobertura()
    assert resumen["total_preguntas"] == len(BANCO_PREGUNTAS) == 364
    assert resumen["por_estado"]["implementado"] == 308
    assert resumen["por_estado"]["no_requiere_apoyo"] == 56
    assert resumen["por_estado"]["pendiente"] == 0
    assert resumen["por_estado"]["revisado"] == 0
    assert resumen["por_estado"]["requiere_correccion"] == 0


def test_coherencia_matematica_de_parametros_con_enunciados():
    # Piloto:
    p1 = obtener_apoyo_pregunta("P-MA01-01-A")["parametros"]
    assert 20 in p1["marcas_ocultas"]
    assert 20 not in p1["marcas_etiquetadas"]

    p2 = obtener_apoyo_pregunta("P-MA02-09-A")["parametros"]["grupos"]
    assert p2[0]["decenas"] * 10 + p2[0]["unidades"] == 34
    assert p2[1]["decenas"] * 10 + p2[1]["unidades"] == 25

    # Lote 2:
    p_marco = obtener_apoyo_pregunta("P-MA01-06-A")["parametros"]
    assert (p_marco["total"], p_marco["llenos"]) == (10, 7)

    p_recta3 = obtener_apoyo_pregunta("P-MA03-01-A")["parametros"]
    assert 436 in p_recta3["marcas_ocultas"]
    assert 436 not in p_recta3["marcas_etiquetadas"]

    p_div = obtener_apoyo_pregunta("P-MA04-06-A")["parametros"]["grupos"][0]
    assert p_div["decenas"] * 10 + p_div["unidades"] == 84

    p_dec = obtener_apoyo_pregunta("P-MA04-11-A")["parametros"]
    assert p_dec["cuadritos_pintados"] == 7

    p_trunc = obtener_apoyo_pregunta("P-MA08-16-A")["parametros"]
    assert p_trunc["eje_min"] == 96
    assert [b["valor"] for b in p_trunc["barras"]] == [98, 100]

    # Las preguntas "No requiere apoyo" NO devuelven apoyo al estudiante.
    for pid in PREGUNTAS_SIN_APOYO:
        assert obtener_apoyo_pregunta(pid) is None


def test_determinismo_e_inmutabilidad_de_consulta():
    a1 = obtener_apoyo_pregunta("P-MA03-21-A")
    a2 = obtener_apoyo_pregunta("P-MA03-21-A")
    assert a1 == a2
    a1["titulo"] = "mutado"
    assert obtener_apoyo_pregunta("P-MA03-21-A")["titulo"] != "mutado"
    assert len(listar_apoyos_disponibles()) == 308
    assert obtener_apoyo_pregunta("P-NO-EXISTE") is None


def test_endpoint_api_apoyos_disponible_y_no_disponible():
    for pid in CATALOGO_APOYOS:
        resp = client_api.get(f"/apoyos/{pid}")
        assert resp.status_code == 200
        body = resp.json()
        assert body["disponible"] is True
        assert body["apoyo"]["pregunta_id"] == pid
        assert body["apoyo"]["tipo_componente"] in TIPOS_COMPONENTE_VALIDOS

    # Pregunta "No requiere apoyo" e ID inexistente: ambas devuelven disponible=False.
    for pid_sin in ("P-MA02-02-A", "P-MA08-01-B", "P-INEXISTENTE"):
        resp_sin = client_api.get(f"/apoyos/{pid_sin}")
        assert resp_sin.status_code == 200
        assert resp_sin.json() == {"disponible": False, "apoyo": None}


def test_endpoint_docente_banco_apoyos_y_proteccion_acceso(monkeypatch):
    resp = client_api.get("/docente/banco-apoyos")
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["resumen"]["total_preguntas"] == 364
    assert len(datos["preguntas"]) == 364
    assert {e["id"] for e in datos["estados_revision"]} == set(ESTADOS_REVISION_VALIDOS)

    # Verifica que incluye respuesta_esperada solo en el catálogo docente y el mismo objeto apoyo.
    ejemplo = next(p for p in datos["preguntas"] if p["pregunta_id"] == "P-MA04-08-A")
    assert ejemplo["respuesta_esperada"] == "5/8"
    assert ejemplo["estado_revision"] == "implementado"
    assert ejemplo["apoyo"]["tipo_componente"] == "modelo_fraccion"

    # Cuando hay SIGRA_CLAVE_DOCENTE configurada, el proxy exige cookie docente (401).
    monkeypatch.setenv("SIGRA_CLAVE_DOCENTE", "clave-prueba-123")
    interfaz_main.TOKENS_DOCENTE.clear()
    resp_401 = client_interfaz.get("/api/docente/banco-apoyos")
    assert resp_401.status_code == 401


def test_interfaz_sirve_modulo_js_boton_estudiante_y_seccion_docente():
    resp_js = client_interfaz.get("/apoyos_pedagogicos.js")
    assert resp_js.status_code == 200
    assert "javascript" in resp_js.headers["content-type"]
    for tipo in TIPOS_COMPONENTE_VALIDOS:
        assert tipo in resp_js.text

    resp_html = client_interfaz.get("/")
    assert resp_html.status_code == 200
    # Vista estudiante (sin cambios de distribución):
    assert 'id="btn-ver-apoyo"' in resp_html.text
    assert 'id="contenedor-apoyo-pedagogico"' in resp_html.text
    # Nueva sección docente dentro de #vista-docente:
    assert 'id="seccion-banco-apoyos"' in resp_html.text
    assert "Banco de preguntas y apoyos" in resp_html.text
    assert 'id="filtro-banco-busqueda"' in resp_html.text
    assert 'id="filtro-banco-estado"' in resp_html.text
    # Reutilización del mismo renderizador en evaluación y Panel Docente:
    assert resp_html.text.count("SigraApoyosPedagogicos.renderizarApoyoHtml") >= 2
