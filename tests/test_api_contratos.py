"""Pruebas de contratos HTTP para la API y la interfaz de SIGRA 2.0."""


def test_salud_devuelve_estado_y_conteos_curriculares(cliente_api):
    resp = cliente_api.get("/salud")
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["estado"] == "ok"
    assert datos["servicio"] == "sigra-api"
    assert datos["modo_rag"] == "simulado"
    assert datos["cursos_habilitados"] == [1, 2, 3, 4, 5, 6, 7, 8]
    assert datos["total_oas"] >= 40
    assert datos["total_preguntas"] >= 80
    assert datos["corpus_documentos"] == 14


def test_mapa_curricular_filtra_por_curso_y_verifica_aciclidad(cliente_api):
    r_todo = cliente_api.get("/mapa-curricular")
    assert r_todo.status_code == 200
    assert r_todo.json()["grafo_sin_ciclos"] is True

    r_6 = cliente_api.get("/mapa-curricular?curso=6")
    assert r_6.status_code == 200
    datos_6 = r_6.json()
    assert datos_6["curso_diagnostico"] == 6
    assert "MA05 OA 04" in datos_6["oas_entrada"]


def test_diagnostico_rechaza_entradas_invalidas_y_sesion_inexistente(cliente_api):
    r_curso = cliente_api.post("/diagnosticos/iniciar", json={"curso": 9})
    assert r_curso.status_code == 422
    assert r_curso.json()["codigo"] == "entrada_invalida"

    r_extra = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "nombre": "dato_personal"})
    assert r_extra.status_code == 422
    assert r_extra.json()["codigo"] == "entrada_invalida"

    r_404 = cliente_api.get("/diagnosticos/noexiste123/resultado")
    assert r_404.status_code == 404
    assert r_404.json()["codigo"] == "sesion_no_encontrada"


def test_temas_devuelve_seis_temas_matematicos(cliente_api):
    resp = cliente_api.get("/temas")
    assert resp.status_code == 200
    temas = resp.json()
    assert len(temas) == 6
    assert all("archivo" in t and "titulo" in t and "cursos_sugeridos" in t for t in temas)


def test_consulta_valida_cumple_contrato_completo(cliente_api):
    resp = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Cómo calculo el promedio de 4, 6 y 8?", "curso": 6, "k": 2},
    )
    assert resp.status_code == 200
    datos = resp.json()
    assert datos["modo"] == "simulado"
    assert datos["curso"] == 6
    assert datos["sin_respaldo"] is False
    assert "promedio_aritmetico.md" in datos["fuentes"]
    assert isinstance(datos["trace_id"], str) and len(datos["trace_id"]) == 12
    assert isinstance(datos["latencia_ms"], int) and datos["latencia_ms"] >= 0


def test_rechaza_campos_extra_y_tipos_no_estrictos(cliente_api):
    resp_extra = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Qué es el área?", "curso": 5, "extra": "prohibido"},
    )
    assert resp_extra.status_code == 422
    assert resp_extra.json()["codigo"] == "entrada_invalida"

    resp_tipo = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Qué es el área?", "curso": "5"},
    )
    assert resp_tipo.status_code == 422
    assert resp_tipo.json()["codigo"] == "entrada_invalida"


def test_errores_404_y_405_uniformes(cliente_api):
    r404 = cliente_api.get("/ruta-inexistente")
    assert r404.status_code == 404
    assert r404.json()["codigo"] == "no_encontrado"

    r405 = cliente_api.get("/consultas")
    assert r405.status_code == 405
    assert r405.json()["codigo"] == "metodo_no_permitido"


def test_modo_real_sin_clave_responde_503(cliente_api, monkeypatch):
    monkeypatch.setenv("SIGRA_MODO", "real")
    resp = cliente_api.post(
        "/consultas",
        json={"pregunta": "¿Cómo despejo una ecuación?", "curso": 8},
    )
    assert resp.status_code == 503
    datos = resp.json()
    assert datos["codigo"] == "motor_no_disponible"
    assert "GEMINI_API_KEY" in datos["mensaje"]


def test_interfaz_sirve_html_y_salud(cliente_interfaz):
    r_html = cliente_interfaz.get("/")
    assert r_html.status_code == 200
    assert "Evaluación diagnóstica adaptativa" in r_html.text

    r_salud = cliente_interfaz.get("/salud")
    assert r_salud.status_code == 200
    assert r_salud.json()["servicio"] == "sigra-interfaz"


def test_interfaz_incluye_informe_local_sin_enviar_nombre_a_la_api(cliente_interfaz, cliente_api):
    html = cliente_interfaz.get("/").text
    assert 'id="nombre-estudiante"' in html
    assert 'id="btn-descargar-informe"' in html
    assert 'id="btn-imprimir-pdf"' in html
    assert "new Blob(" in html
    assert "function escaparHtml(" in html
    assert "nunca se envía a la API" in html

    # Doble garantía en el backend: la API sigue rechazando cualquier campo 'nombre'.
    r_rechazo = cliente_api.post("/diagnosticos/iniciar", json={"curso": 6, "nombre": "Estudiante Demo"})
    assert r_rechazo.status_code == 422
    assert r_rechazo.json()["codigo"] == "entrada_invalida"
