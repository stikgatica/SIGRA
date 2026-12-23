"""Sublotes ampliados de modalidades alternativas de respuesta para SIGRA (Fase 2.3).

Contiene 96 preguntas adicionales (Sublotes 3 a 6) auditadas por concordancia
estricta con la habilidad evaluada:
- Construcción manipulativa solo en operaciones/cálculos (nunca calco de dibujos
  ni traducción automática de composición posicional).
- Selección de representaciones solo con opciones literales del enunciado.
- Teclado matemático adaptado con los símbolos pertinentes a cada respuesta.
"""

from __future__ import annotations

MODALIDADES_LOTES_AMPLIADOS: dict[str, dict] = {
    # =========================================================================
    # A. Selección de representaciones — solo opciones explícitas del enunciado (21)
    # =========================================================================
    "P-MA01-04-A": {
        "pregunta_id": "P-MA01-04-A",
        "fundamentacion": "Permite seleccionar entre los tres números explícitos del enunciado (9, 14 o 12).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "9", "valor": "9"},
                    {"etiqueta": "14", "valor": "14"},
                    {"etiqueta": "12", "valor": "12"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-05-B": {
        "pregunta_id": "P-MA01-05-B",
        "fundamentacion": "Permite seleccionar entre las tres estimaciones explícitas del enunciado (2, 8 o 16).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "2 dulces", "valor": "2"},
                    {"etiqueta": "8 dulces", "valor": "8"},
                    {"etiqueta": "16 dulces", "valor": "16"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-11-A": {
        "pregunta_id": "P-MA01-11-A",
        "fundamentacion": "Permite seleccionar entre las dos figuras del patrón explícito (estrella o luna).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Estrella", "valor": "estrella"},
                    {"etiqueta": "Luna", "valor": "luna"},
                ],
            },
        ],
    },
    "P-MA01-15-B": {
        "pregunta_id": "P-MA01-15-B",
        "fundamentacion": "Permite seleccionar entre las dos opciones explícitas del enunciado (recta o curva).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Recta", "valor": "recta"},
                    {"etiqueta": "Curva", "valor": "curva"},
                ],
            },
        ],
    },
    "P-MA01-16-A": {
        "pregunta_id": "P-MA01-16-A",
        "fundamentacion": "Permite seleccionar entre las dos actividades explícitas del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Lavarse las manos", "valor": "lavarse las manos"},
                    {"etiqueta": "Atarse un zapato", "valor": "atarse un zapato"},
                ],
            },
        ],
    },
    "P-MA01-16-B": {
        "pregunta_id": "P-MA01-16-B",
        "fundamentacion": "Permite seleccionar entre las dos actividades explícitas del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Cruzar la sala", "valor": "cruzar la sala"},
                    {"etiqueta": "Escribir su nombre", "valor": "escribir su nombre"},
                ],
            },
        ],
    },
    "P-MA01-18-B": {
        "pregunta_id": "P-MA01-18-B",
        "fundamentacion": "Permite seleccionar entre las dos cintas explícitas del enunciado (amarilla o celeste).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Amarilla", "valor": "amarilla"},
                    {"etiqueta": "Celeste", "valor": "celeste"},
                ],
            },
        ],
    },
    "P-MA02-03-A": {
        "pregunta_id": "P-MA02-03-A",
        "fundamentacion": "Permite seleccionar entre las dos cantidades explícitas del enunciado (49 o 52).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "49", "valor": "49"},
                    {"etiqueta": "52", "valor": "52"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA03-11-B": {
        "pregunta_id": "P-MA03-11-B",
        "fundamentacion": "Permite seleccionar entre las dos fracciones explícitas del enunciado (1/4 o 3/4).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "1/4", "valor": "1/4"},
                    {"etiqueta": "3/4", "valor": "3/4"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA03-17-B": {
        "pregunta_id": "P-MA03-17-B",
        "fundamentacion": "Permite seleccionar entre los tres movimientos explícitos del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Traslación", "valor": "traslación"},
                    {"etiqueta": "Reflexión", "valor": "reflexión"},
                    {"etiqueta": "Rotación", "valor": "rotación"},
                ],
            },
        ],
    },
    "P-MA04-08-B": {
        "pregunta_id": "P-MA04-08-B",
        "fundamentacion": "Permite seleccionar entre las dos fracciones explícitas del enunciado (1/2 o 1/5).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "1/2", "valor": "1/2"},
                    {"etiqueta": "1/5", "valor": "1/5"},
                ],
            },
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA04-25-B": {
        "pregunta_id": "P-MA04-25-B",
        "fundamentacion": "Permite seleccionar entre las dos opciones explícitas del enunciado (Sí o No).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Sí", "valor": "Sí"},
                    {"etiqueta": "No", "valor": "No"},
                ],
            },
        ],
    },
    "P-MA05-17-B": {
        "pregunta_id": "P-MA05-17-B",
        "fundamentacion": "Permite seleccionar entre las dos relaciones explícitas del enunciado (paralelas o perpendiculares).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Paralelas", "valor": "paralelas"},
                    {"etiqueta": "Perpendiculares", "valor": "perpendiculares"},
                ],
            },
        ],
    },
    "P-MA05-18-B": {
        "pregunta_id": "P-MA05-18-B",
        "fundamentacion": "Permite seleccionar entre las dos respuestas explícitas del enunciado (sí o no).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Sí", "valor": "sí"},
                    {"etiqueta": "No", "valor": "no"},
                ],
            },
        ],
    },
    "P-MA05-19-A": {
        "pregunta_id": "P-MA05-19-A",
        "fundamentacion": "Permite seleccionar entre las tres unidades explícitas del enunciado (m, cm o mm).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Metros (m)", "valor": "m"},
                    {"etiqueta": "Centímetros (cm)", "valor": "cm"},
                    {"etiqueta": "Milímetros (mm)", "valor": "mm"},
                ],
            },
        ],
    },
    "P-MA05-25-B": {
        "pregunta_id": "P-MA05-25-B",
        "fundamentacion": "Permite seleccionar entre las dos bolsas explícitas del enunciado (A o B).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Bolsa A", "valor": "A"},
                    {"etiqueta": "Bolsa B", "valor": "B"},
                ],
            },
        ],
    },
    "P-MA06-12-B": {
        "pregunta_id": "P-MA06-12-B",
        "fundamentacion": "Permite seleccionar entre las dos respuestas explícitas del enunciado (sí o no).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Sí", "valor": "sí"},
                    {"etiqueta": "No", "valor": "no"},
                ],
            },
        ],
    },
    "P-MA06-22-A": {
        "pregunta_id": "P-MA06-22-A",
        "fundamentacion": "Permite seleccionar entre los dos equipos explícitos del enunciado (A o B).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Equipo A", "valor": "A"},
                    {"etiqueta": "Equipo B", "valor": "B"},
                ],
            },
        ],
    },
    "P-MA06-23-B": {
        "pregunta_id": "P-MA06-23-B",
        "fundamentacion": "Permite seleccionar entre las tres opciones explícitas del enunciado (Cara, Sello o ambos igual).",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Cara", "valor": "Cara"},
                    {"etiqueta": "Sello", "valor": "Sello"},
                    {"etiqueta": "Ambos igual", "valor": "ambos igual"},
                ],
            },
        ],
    },
    "P-MA07-12-A": {
        "pregunta_id": "P-MA07-12-A",
        "fundamentacion": "Permite seleccionar entre los tres conceptos geométricos explícitos del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Altura", "valor": "altura"},
                    {"etiqueta": "Bisectriz", "valor": "bisectriz"},
                    {"etiqueta": "Mediana", "valor": "mediana"},
                ],
            },
        ],
    },
    "P-MA08-16-B": {
        "pregunta_id": "P-MA08-16-B",
        "fundamentacion": "Permite seleccionar entre los dos tipos de gráfico explícitos del enunciado.",
        "modalidades": [
            {
                "tipo": "seleccion_representaciones",
                "opciones": [
                    {"etiqueta": "Gráfico de línea", "valor": "gráfico de línea"},
                    {"etiqueta": "Gráfico circular", "valor": "gráfico circular"},
                ],
            },
        ],
    },
    # =========================================================================
    # B. Ordenamiento interactivo accesible (1)
    # =========================================================================
    "P-MA02-03-B": {
        "pregunta_id": "P-MA02-03-B",
        "fundamentacion": "Permite ordenar 84, 48 y 79 de menor a mayor con botones accesibles y tomar el menor.",
        "modalidades": [
            {
                "tipo": "ordenamiento_interactivo",
                "elementos": ["84", "48", "79"],
                "modo_salida": "primero",
                "indicacion": "Ordena de menor a mayor con ← y →; la respuesta tomará el puntaje menor.",
            },
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    # =========================================================================
    # C. Construcción manipulativa en operaciones/cálculos (14)
    # =========================================================================
    "P-MA05-09-B": {
        "pregunta_id": "P-MA05-09-B",
        "fundamentacion": "Requiere operar 2/3 - 1/6 convirtiendo a sextos para construir la fracción resultante (3/6 o 1/2).",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/"]},
        ],
    },
    "P-MA07-02-A": {
        "pregunta_id": "P-MA07-02-A",
        "fundamentacion": "Requiere calcular la mitad de 3/5 (multiplicación de fracciones) y construir 3/10 en la barra.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "barra_fraccion", "min_partes": 2, "max_partes": 10},
            {"tipo": "teclado_matematico", "teclas_extra": ["/", ","]},
        ],
    },
    "P-MA01-09-B": {
        "pregunta_id": "P-MA01-09-B",
        "fundamentacion": "Requiere resolver la sustracción 15 - 6 y construir el resto con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-10-A": {
        "pregunta_id": "P-MA01-10-A",
        "fundamentacion": "Requiere aplicar la relación inversa (12 - 4) y construir el resultado con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-19-B": {
        "pregunta_id": "P-MA01-19-B",
        "fundamentacion": "Requiere sumar los votos (5 + 3) y construir el total con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-06-B": {
        "pregunta_id": "P-MA02-06-B",
        "fundamentacion": "Requiere calcular 16 - 8 usando mitades y construir la cantidad con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-13-B": {
        "pregunta_id": "P-MA02-13-B",
        "fundamentacion": "Requiere equilibrar 9 + 6 = 10 + ? y construir el valor faltante con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-21-B": {
        "pregunta_id": "P-MA02-21-B",
        "fundamentacion": "Requiere deducir el complemento 10 - 6 del gráfico y construir la cantidad con fichas.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "fichas_marco_diez", "maximo": 10},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-07-A": {
        "pregunta_id": "P-MA01-07-A",
        "fundamentacion": "Requiere calcular 8 + 5 completando 10 y construir el total en decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA01-07-B": {
        "pregunta_id": "P-MA01-07-B",
        "fundamentacion": "Requiere calcular 6 + 7 usando dobles y construir el total en decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-06-A": {
        "pregunta_id": "P-MA02-06-A",
        "fundamentacion": "Requiere calcular 9 + 7 y construir el total en decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-09-B": {
        "pregunta_id": "P-MA02-09-B",
        "fundamentacion": "Requiere restar 58 - 23 y construir el resultado con decenas y unidades.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 9, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-10-A": {
        "pregunta_id": "P-MA02-10-A",
        "fundamentacion": "Requiere aplicar la familia de operaciones (35 - 20) y construir el resultado con bloques.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    "P-MA02-11-A": {
        "pregunta_id": "P-MA02-11-A",
        "fundamentacion": "Requiere calcular 4 grupos de 5 (20) y construir el total con bloques de decena.",
        "modalidades": [
            {"tipo": "construccion_manipulativa", "subtipo": "bloques_du", "max_decenas": 5, "max_unidades": 9},
            {"tipo": "teclado_matematico", "teclas_extra": []},
        ],
    },
    # =========================================================================
    # D. Teclado matemático digital (60 preguntas: coordenadas, %, fracciones,
    #    decimales, negativos, potencias/álgebra y numéricas con resguardo)
    # =========================================================================
    # --- Coordenadas (3) ---
    "P-MA07-14-B": {
        "pregunta_id": "P-MA07-14-B",
        "fundamentacion": "Teclado con paréntesis, signo negativo y coma para ingresar coordenadas en el plano.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]}],
    },
    "P-MA08-13-A": {
        "pregunta_id": "P-MA08-13-A",
        "fundamentacion": "Teclado con paréntesis, signo negativo y coma para coordenadas de reflexión.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]}],
    },
    "P-MA08-14-B": {
        "pregunta_id": "P-MA08-14-B",
        "fundamentacion": "Teclado con paréntesis, signo negativo y coma para doble reflexión en el plano.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["(", "-", ",", " ", ")"]}],
    },
    # --- Porcentajes (5) ---
    "P-MA07-15-A": {
        "pregunta_id": "P-MA07-15-A",
        "fundamentacion": "Teclado matemático con % para responder frecuencia relativa porcentual.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["%"]}],
    },
    "P-MA07-16-A": {
        "pregunta_id": "P-MA07-16-A",
        "fundamentacion": "Teclado matemático con % para responder porcentaje de datos.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["%"]}],
    },
    "P-MA07-18-A": {
        "pregunta_id": "P-MA07-18-A",
        "fundamentacion": "Teclado matemático con % para responder probabilidad frecuencial porcentual.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["%"]}],
    },
    "P-MA08-15-A": {
        "pregunta_id": "P-MA08-15-A",
        "fundamentacion": "Teclado matemático con % para interpretar percentiles.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["%"]}],
    },
    "P-MA08-15-B": {
        "pregunta_id": "P-MA08-15-B",
        "fundamentacion": "Teclado matemático con % para interpretar cuartiles.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["%"]}],
    },
    # --- Fracciones y números mixtos solo teclado (12) ---
    "P-MA04-10-A": {
        "pregunta_id": "P-MA04-10-A",
        "fundamentacion": "Solo teclado con espacio y '/' para resguardar la escritura simbólica de número mixto.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" ", "/"]}],
    },
    "P-MA05-07-A": {
        "pregunta_id": "P-MA05-07-A",
        "fundamentacion": "Solo teclado con '/' para resguardar la amplificación exacta de fracciones.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA05-07-B": {
        "pregunta_id": "P-MA05-07-B",
        "fundamentacion": "Solo teclado con '/' para resguardar la simplificación exacta de fracciones.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA05-08-A": {
        "pregunta_id": "P-MA05-08-A",
        "fundamentacion": "Solo teclado con espacio y '/' para convertir fracción impropia a número mixto.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" ", "/"]}],
    },
    "P-MA05-08-B": {
        "pregunta_id": "P-MA05-08-B",
        "fundamentacion": "Solo teclado con '/' para convertir número mixto a fracción impropia.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA06-05-A": {
        "pregunta_id": "P-MA06-05-A",
        "fundamentacion": "Solo teclado con espacio y '/' para expresar fracción impropia como número mixto.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" ", "/"]}],
    },
    "P-MA06-06-B": {
        "pregunta_id": "P-MA06-06-B",
        "fundamentacion": "Teclado con espacio y '/' para responder fracción impropia o número mixto.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" ", "/"]}],
    },
    "P-MA07-03-A": {
        "pregunta_id": "P-MA07-03-A",
        "fundamentacion": "Teclado con '/' para escribir el producto de fracciones.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA07-19-A": {
        "pregunta_id": "P-MA07-19-A",
        "fundamentacion": "Teclado con '/' para escribir la probabilidad teórica como fracción irreducible.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA07-19-B": {
        "pregunta_id": "P-MA07-19-B",
        "fundamentacion": "Teclado con '/' para escribir la probabilidad teórica como fracción irreducible.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    "P-MA08-02-A": {
        "pregunta_id": "P-MA08-02-A",
        "fundamentacion": "Teclado con '-' y '/' para multiplicar racionales con signo negativo.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["-", "/"]}],
    },
    "P-MA08-17-B": {
        "pregunta_id": "P-MA08-17-B",
        "fundamentacion": "Teclado con '/' para escribir la probabilidad compuesta como fracción irreducible.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["/"]}],
    },
    # --- Decimales (13) ---
    "P-MA04-11-A": {
        "pregunta_id": "P-MA04-11-A",
        "fundamentacion": "Teclado matemático con coma decimal para escribir centésimos.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA04-11-B": {
        "pregunta_id": "P-MA04-11-B",
        "fundamentacion": "Teclado matemático con coma decimal para relacionar fracción y decimal.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA04-12-B": {
        "pregunta_id": "P-MA04-12-B",
        "fundamentacion": "Teclado matemático con coma decimal para sustracción de decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-10-A": {
        "pregunta_id": "P-MA05-10-A",
        "fundamentacion": "Teclado matemático con coma decimal para escribir milésimos.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-10-B": {
        "pregunta_id": "P-MA05-10-B",
        "fundamentacion": "Teclado matemático con coma decimal para convertir fracción decimal.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-11-A": {
        "pregunta_id": "P-MA05-11-A",
        "fundamentacion": "Teclado matemático con coma decimal para comparar decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-12-A": {
        "pregunta_id": "P-MA05-12-A",
        "fundamentacion": "Teclado matemático con coma decimal para sumar decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-12-B": {
        "pregunta_id": "P-MA05-12-B",
        "fundamentacion": "Teclado matemático con coma decimal para restar decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA05-13-B": {
        "pregunta_id": "P-MA05-13-B",
        "fundamentacion": "Teclado matemático con coma decimal para resolver problema con decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA06-07-A": {
        "pregunta_id": "P-MA06-07-A",
        "fundamentacion": "Teclado matemático con coma decimal para multiplicar decimal por natural.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA06-07-B": {
        "pregunta_id": "P-MA06-07-B",
        "fundamentacion": "Teclado matemático con coma decimal para dividir decimal por natural.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA06-08-B": {
        "pregunta_id": "P-MA06-08-B",
        "fundamentacion": "Teclado matemático con coma decimal para problema de división con decimales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    "P-MA07-18-B": {
        "pregunta_id": "P-MA07-18-B",
        "fundamentacion": "Teclado matemático con coma decimal para probabilidad expresada como decimal.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [","]}],
    },
    # --- Enteros negativos (4) ---
    "P-MA07-06-B": {
        "pregunta_id": "P-MA07-06-B",
        "fundamentacion": "Teclado matemático con signo negativo para evaluar expresión algebraica.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["-"]}],
    },
    "P-MA08-01-B": {
        "pregunta_id": "P-MA08-01-B",
        "fundamentacion": "Teclado matemático con signo negativo para multiplicación/división de enteros.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["-"]}],
    },
    "P-MA08-02-B": {
        "pregunta_id": "P-MA08-02-B",
        "fundamentacion": "Teclado matemático con signo negativo para operaciones con racionales.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["-", ","]}],
    },
    "P-MA08-07-A": {
        "pregunta_id": "P-MA08-07-A",
        "fundamentacion": "Teclado matemático con signo negativo para pendiente/razón de cambio.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["-"]}],
    },
    # --- Potencias, álgebra, intervalos e inecuaciones (12) ---
    "P-MA06-05-B": {
        "pregunta_id": "P-MA06-05-B",
        "fundamentacion": "Teclado numérico con conector ' y ' para indicar dos naturales consecutivos.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" y "]}],
    },
    "P-MA06-10-A": {
        "pregunta_id": "P-MA06-10-A",
        "fundamentacion": "Teclado algebraico táctil con x, + y - para escribir la expresión.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", " ", "+", "-"]}],
    },
    "P-MA07-05-B": {
        "pregunta_id": "P-MA07-05-B",
        "fundamentacion": "Teclado con coma, signo × y ^ para facilitar el formato de notación científica.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [",", " ", "×", "^"]}],
    },
    "P-MA07-06-A": {
        "pregunta_id": "P-MA07-06-A",
        "fundamentacion": "Teclado algebraico táctil con n, + y - para lenguaje algebraico.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["n", " ", "+", "-"]}],
    },
    "P-MA07-07-A": {
        "pregunta_id": "P-MA07-07-A",
        "fundamentacion": "Teclado algebraico táctil con x, y, + y - para reducción de términos semejantes.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", "y", " ", "+", "-"]}],
    },
    "P-MA08-03-B": {
        "pregunta_id": "P-MA08-03-B",
        "fundamentacion": "Teclado matemático con ^ para potencia de una potencia.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["^"]}],
    },
    "P-MA08-04-B": {
        "pregunta_id": "P-MA08-04-B",
        "fundamentacion": "Teclado numérico con conector ' y ' para acotar la raíz cuadrada entre consecutivos.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": [" y "]}],
    },
    "P-MA08-06-A": {
        "pregunta_id": "P-MA08-06-A",
        "fundamentacion": "Teclado algebraico con x, + y - para desarrollar propiedad distributiva.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", " ", "+", "-"]}],
    },
    "P-MA08-06-B": {
        "pregunta_id": "P-MA08-06-B",
        "fundamentacion": "Teclado algebraico con x, (, ), + y - para factorización.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", "(", ")", " ", "+", "-"]}],
    },
    "P-MA08-09-A": {
        "pregunta_id": "P-MA08-09-A",
        "fundamentacion": "Teclado con x, <, > y - para expresar la solución de la inecuación.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", " ", "<", ">", "-"]}],
    },
    "P-MA08-09-B": {
        "pregunta_id": "P-MA08-09-B",
        "fundamentacion": "Teclado con x, <, > y - para expresar la solución de la inecuación con coeficiente negativo.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", " ", "<", ">", "-"]}],
    },
    "P-MA08-10-B": {
        "pregunta_id": "P-MA08-10-B",
        "fundamentacion": "Teclado algebraico con x, + y - para escribir la expresión de la función afín.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": ["x", " ", "+", "-"]}],
    },
    # --- Numéricas 1.º y 2.º con resguardo de validez posicional/escritura (11) ---
    "P-MA01-01-A": {
        "pregunta_id": "P-MA01-01-A",
        "fundamentacion": "Teclado numérico táctil para completar el conteo de 5 en 5 sin barrera de teclado físico.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA01-01-B": {
        "pregunta_id": "P-MA01-01-B",
        "fundamentacion": "Teclado numérico táctil para completar el conteo regresivo de 2 en 2.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA01-03-A": {
        "pregunta_id": "P-MA01-03-A",
        "fundamentacion": "Solo teclado numérico: resguarda la escritura simbólica de 'diecisiete' sin bloques que lo traduzcan.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA01-03-B": {
        "pregunta_id": "P-MA01-03-B",
        "fundamentacion": "Solo teclado numérico: resguarda la composición simbólica de 10 y 4 sin calco manipulativo.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA01-06-B": {
        "pregunta_id": "P-MA01-06-B",
        "fundamentacion": "Teclado numérico táctil para completar la descomposición 14 = 10 + ?.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA01-08-B": {
        "pregunta_id": "P-MA01-08-B",
        "fundamentacion": "Solo teclado numérico: resguarda la identificación de unidades sueltas en 15.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA02-02-A": {
        "pregunta_id": "P-MA02-02-A",
        "fundamentacion": "Solo teclado numérico: resguarda la escritura de 'setenta y seis' en dígitos sin traducción automática.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA02-02-B": {
        "pregunta_id": "P-MA02-02-B",
        "fundamentacion": "Solo teclado numérico: resguarda la traducción de 5 barras de 10 y 9 cubos a 59 sin calco.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA02-05-A": {
        "pregunta_id": "P-MA02-05-A",
        "fundamentacion": "Solo teclado numérico: resguarda el valor posicional en 73 = ___ + 3.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA02-07-A": {
        "pregunta_id": "P-MA02-07-A",
        "fundamentacion": "Solo teclado numérico: resguarda la identificación del valor relativo del dígito 8 en 84.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
    "P-MA02-07-B": {
        "pregunta_id": "P-MA02-07-B",
        "fundamentacion": "Solo teclado numérico: resguarda la composición simbólica de 6 grupos de 10 y 2 sueltas a 62.",
        "modalidades": [{"tipo": "teclado_matematico", "teclas_extra": []}],
    },
}
