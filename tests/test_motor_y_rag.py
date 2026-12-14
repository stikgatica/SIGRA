"""Pruebas parciales del corpus, recuperación y motor SIGRA 2.0 (Bloque 39)."""

import pytest

from sigra.motor import MotorNoDisponibleError, MotorSIGRA
from sigra.rag import cargar_documentos_corpus, preparar_chunks, recuperar_simulado


def test_corpus_contiene_documentos_temas_y_niveles_con_firma():
    docs = cargar_documentos_corpus(incluir_niveles=True)
    assert len(docs) == 14  # 6 temas base + 8 guías por nivel (1.º a 8.º)
    for doc in docs:
        assert doc["fuente"].endswith(".md")
        assert len(doc["firma"]) == 64  # SHA-256 hexadecimal
        assert len(doc["contenido"]) > 100

    chunks = preparar_chunks(incluir_niveles=True)
    assert len(chunks) >= 30


@pytest.mark.parametrize(
    ("pregunta", "archivo_esperado"),
    [
        ("¿Cómo hago una suma con reserva y una resta con canje?", "operaciones_basicas.md"),
        ("¿Cuál es el perímetro y área de un rectángulo?", "perimetro_y_area.md"),
        ("¿Cómo amplifico fracciones equivalentes?", "fracciones_equivalentes.md"),
        ("¿Cómo se calcula el promedio de tres notas?", "promedio_aritmetico.md"),
        ("¿Cómo calculo el 20 % de porcentaje de un número?", "razones_y_porcentajes.md"),
        ("¿Cómo despejo la incógnita en una ecuación lineal?", "ecuaciones_primer_grado.md"),
    ],
)
def test_recuperacion_simulada_encuentra_cada_tema(pregunta, archivo_esperado):
    fragmentos = recuperar_simulado(pregunta, k=2)
    assert fragmentos, f"No se recuperaron fragmentos para: {pregunta}"
    fuentes = [f["fuente"] for f in fragmentos]
    assert archivo_esperado in fuentes


def test_curso_influye_realmente_en_nivel_y_guia():
    motor = MotorSIGRA()
    r_inicial = motor.consultar("¿Cómo calculo el perímetro de un rectángulo?", curso=2, modo_forzado="simulado")
    r_intermedio = motor.consultar("¿Cómo calculo el perímetro de un rectángulo?", curso=5, modo_forzado="simulado")
    r_avanzado = motor.consultar("¿Cómo calculo el perímetro de un rectángulo?", curso=8, modo_forzado="simulado")

    assert r_inicial["nivel_explicacion"] == "inicial (1.º a 4.º básico)"
    assert r_intermedio["nivel_explicacion"] == "intermedio (5.º a 6.º básico)"
    assert r_avanzado["nivel_explicacion"] == "avanzado (7.º a 8.º básico)"
    assert r_inicial["respuesta"] != r_avanzado["respuesta"]
    assert "pasos cortos" in r_inicial["respuesta"]
    assert "formalmente" in r_avanzado["respuesta"]


def test_formato_pista_y_explicacion_son_distintos():
    motor = MotorSIGRA()
    r_exp = motor.consultar("¿Cómo obtengo fracciones equivalentes?", curso=5, formato="explicacion", modo_forzado="simulado")
    r_pista = motor.consultar("¿Cómo obtengo fracciones equivalentes?", curso=5, formato="pista", modo_forzado="simulado")
    assert "Explicación basada en el corpus:" in r_exp["respuesta"]
    assert "Pista:" in r_pista["respuesta"]


def test_modo_real_con_doble_local_verifica_citas_y_uso():
    def doble_recuperador(_pregunta, _k):
        return [{"fuente": "fracciones_equivalentes.md", "contenido": "2/3 y 4/6 son equivalentes."}]

    prompts_recibidos = []

    def doble_llm(prompt_sistema, prompt_usuario):
        prompts_recibidos.append((prompt_sistema, prompt_usuario))
        return "Multiplica numerador y denominador por el mismo número [1].", {"input_tokens": 40, "output_tokens": 12}

    motor = MotorSIGRA(recuperador_custom=doble_recuperador, invocador_llm_custom=doble_llm)
    res = motor.consultar("¿Qué es una fracción equivalente?", curso=6, modo_forzado="real")

    assert res["modo"] == "real"
    assert res["sin_respaldo"] is False
    assert res["fuentes"] == ["fracciones_equivalentes.md"]
    assert res["uso"] == {"input_tokens": 40, "output_tokens": 12}
    assert "6.º básico" in prompts_recibidos[0][0]


def test_modo_real_sin_clave_lanza_error_explicito(monkeypatch):
    monkeypatch.setenv("SIGRA_MODO", "real")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    motor = MotorSIGRA()
    with pytest.raises(MotorNoDisponibleError) as exc_info:
        motor.consultar("¿Qué es el promedio?", curso=6)

    assert "GEMINI_API_KEY" in str(exc_info.value)


def test_modo_real_respalda_recuperacion_local_si_falla_chroma(monkeypatch):
    """Si Chroma/embeddings falla (ej. límite 429), usa el corpus local y sigue llamando al LLM."""
    monkeypatch.setenv("SIGRA_MODO", "real")

    def fallo_store():
        raise MotorNoDisponibleError("Límite temporal de embeddings")

    def fake_llm(prompt_sistema: str, prompt_usuario: str):
        assert "CONTEXTO:" in prompt_usuario
        return "Explicación real con respaldo local [1].", {"input_tokens": 25, "output_tokens": 10}

    motor = MotorSIGRA(invocador_llm_custom=fake_llm)
    monkeypatch.setattr(motor, "_obtener_store_real", fallo_store)

    res = motor.consultar("¿Cómo calcular fracciones equivalentes?", curso=5)
    assert res["modo"] == "real"
    assert res["sin_respaldo"] is False
    assert len(res["fuentes"]) >= 1
    assert "Explicación real con respaldo local [1]." in res["respuesta"]


def test_construir_mensaje_humano_multimodal_etiqueta_multiples_pizarras():
    """Verifica que cada imagen PNG quede precedida por su etiqueta de OA exacta."""
    from sigra.motor import construir_mensaje_humano_multimodal

    bloques = construir_mensaje_humano_multimodal(
        "CONTEXTO Y EVIDENCIAS",
        imagenes_etiquetadas=[
            {
                "etiqueta": "PIZARRA ADJUNTA DE MA04 OA 06 (B) — Respuesta: 288 | Esperada: 32",
                "url": "data:image/png;base64,iVBORw0KGgo=",
            },
            {
                "etiqueta": "PIZARRA ADJUNTA DE MA04 OA 08 (B) — Respuesta: 1/2 | Esperada: 1/2",
                "url": "data:image/png;base64,iVBORw0KGgo=",
            },
        ],
    )
    assert isinstance(bloques, list)
    assert len(bloques) == 5
    assert bloques[0]["type"] == "text"
    assert "MA04 OA 06" in bloques[1]["text"]
    assert bloques[2]["type"] == "image_url"
    assert "MA04 OA 08" in bloques[3]["text"]
    assert bloques[4]["type"] == "image_url"


def test_extraer_curso_de_oa_y_citas_agrupadas():
    """Verifica que el filtro RAG use el curso del OA (MA07 -> 7) y acepte citas [1, 2]."""
    from sigra.motor import _extraer_curso_de_oa
    from sigra.seguridad import verificar_citas

    assert _extraer_curso_de_oa("MA07 OA 16") == 7
    assert _extraer_curso_de_oa("MA04 OA 18") == 4
    assert _extraer_curso_de_oa(None) is None

    citas = {1: "niveles/nivel_7_basico.md", 2: "niveles/nivel_5_basico.md"}
    valida, fuentes = verificar_citas("Reforzar mediana ordenando datos [1, 2].", citas)
    assert valida is True
    assert fuentes == ["niveles/nivel_7_basico.md", "niveles/nivel_5_basico.md"]

    invalida, _ = verificar_citas("Cita inventada [1, 9].", citas)
    assert invalida is False


def test_calcular_hitos_plan_grupal():
    """Verifica el cálculo automático de los 3 hitos según semanas y clases por semana."""
    from sigra.motor import calcular_hitos_plan_grupal

    hitos_9 = calcular_hitos_plan_grupal(semanas=3, clases_por_semana=3)
    assert hitos_9 == {
        "total_clases": 9,
        "clase_inicial": 1,
        "clase_intermedia": 5,
        "clase_final": 9,
    }

    hitos_8 = calcular_hitos_plan_grupal(semanas=4, clases_por_semana=2)
    assert hitos_8["total_clases"] == 8
    assert hitos_8["clase_inicial"] == 1
    assert hitos_8["clase_intermedia"] == 4
    assert hitos_8["clase_final"] == 8


def test_estimar_tokens_y_costo_observabilidad():
    """Verifica el cálculo de tokens y costo estimado en USD para observabilidad (R12)."""
    from sigra.motor import estimar_tokens_y_costo

    assert estimar_tokens_y_costo(None) == (0, 0, 0.0)
    t_in, t_out, costo = estimar_tokens_y_costo({"input_tokens": 1000, "output_tokens": 500})
    assert t_in == 1000
    assert t_out == 500
    assert costo > 0.0


def test_recuperar_chroma_usa_as_retriever():
    """Verifica que recuperar_chroma delegue en store.as_retriever().invoke() (R2/R3)."""
    from sigra.rag import recuperar_chroma

    class DocFalso:
        def __init__(self):
            self.page_content = "Fracciones equivalentes en 5.º básico."
            self.metadata = {"fuente": "niveles/nivel_5_basico.md", "firma": "abc", "curso": 5, "oas": "MA05 OA 07"}

    class RetrieverFalso:
        def __init__(self, kwargs):
            self.kwargs = kwargs

        def invoke(self, consulta):
            return [DocFalso()]

    class StoreFalso:
        def __init__(self):
            self.llamadas = []

        def as_retriever(self, search_kwargs=None):
            self.llamadas.append(search_kwargs)
            return RetrieverFalso(search_kwargs)

    store = StoreFalso()
    res = recuperar_chroma(store, "fracciones equivalentes", k=3, curso=5)
    assert len(res) == 1
    assert res[0]["fuente"] == "niveles/nivel_5_basico.md"
    assert store.llamadas == [{"k": 3, "filter": {"curso": 5}}]
