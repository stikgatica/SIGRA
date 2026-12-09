"""Consolida la taxonomía SIGRA y las 6 Familias Diagnósticas en mapa_global.json.

Responsabilidades:
- Leer `data/curriculo/taxonomia_sigra.json` y los 6 archivos
  `data/curriculo/familias/familia_*.json`.
- Consolidar los 182 OA únicos de 1.º a 8.º básico en
  `data/curriculo/mapa_global.json` (versión 3.0 — Mapa de Progresión Curricular SIGRA).
- Reciprocar y normalizar `oa_avance` a partir de `prerrequisitos_directos` y
  `oa_retroceso_principal`, manteniendo alias limpios compatibles.
- Validar estrictamente todos los invariantes curriculares y de grafo:
  182/182 OA, 0 referencias rotas, 0 ciclos globales (DFS), 0 OA aislados,
  100% de alcance a aprendizajes fundacionales y >= 2 preguntas diagnósticas por OA.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_CURRICULO = RAIZ / "data" / "curriculo"
DIR_FAMILIAS = DIR_CURRICULO / "familias"
RUTA_TAXONOMIA = DIR_CURRICULO / "taxonomia_sigra.json"
SALIDA_GLOBAL = DIR_CURRICULO / "mapa_global.json"

# Orden canónico de las 6 Familias Diagnósticas SIGRA.
ORDEN_FAMILIAS = [
    "sentido_numerico_y_operaciones",
    "racionales_proporcionalidad_y_potencias",
    "patrones_algebra_y_funciones",
    "espacio_formas_y_transformaciones",
    "magnitudes_y_geometria_metrica",
    "datos_estadistica_y_probabilidad",
]

# Rutas de entrada por curso al inicio del año escolar:
# 1.º básico usa OA basales de 1.º; 2.º a 8.º usan OA basales del curso anterior,
# repartidos equilibradamente en Sesión 1 (Sentido Numérico, Racionales/Proporcionalidad,
# Patrones/Álgebra) y Sesión 2 (Espacio/Formas, Magnitudes/Medición, Datos/Probabilidad).
# 1.º–3.º cubren las 5 familias presentes en 1.º–2.º (6 OA: 3 S1 + 3 S2).
# 4.º–8.º cubren las 6/6 Familias Diagnósticas completas (6–7 OA: 3–4 S1 + 3 S2).
RUTAS_ENTRADA_POR_CURSO: dict[str, list[str]] = {
    "1": ["MA01 OA 06", "MA01 OA 01", "MA01 OA 11", "MA01 OA 14", "MA01 OA 18", "MA01 OA 19"],
    "2": ["MA01 OA 09", "MA01 OA 11", "MA01 OA 12", "MA01 OA 14", "MA01 OA 18", "MA01 OA 19"],
    "3": ["MA02 OA 09", "MA02 OA 11", "MA02 OA 13", "MA02 OA 15", "MA02 OA 19", "MA02 OA 22"],
    "4": ["MA03 OA 08", "MA03 OA 11", "MA03 OA 13", "MA03 OA 15", "MA03 OA 21", "MA03 OA 25"],
    "5": ["MA04 OA 05", "MA04 OA 06", "MA04 OA 08", "MA04 OA 14", "MA04 OA 18", "MA04 OA 23", "MA04 OA 27"],
    "6": ["MA05 OA 04", "MA05 OA 08", "MA05 OA 09", "MA05 OA 15", "MA05 OA 18", "MA05 OA 22", "MA05 OA 23"],
    "7": ["MA06 OA 02", "MA06 OA 04", "MA06 OA 06", "MA06 OA 11", "MA06 OA 13", "MA06 OA 18", "MA06 OA 24"],
    "8": ["MA07 OA 01", "MA07 OA 03", "MA07 OA 04", "MA07 OA 09", "MA07 OA 14", "MA07 OA 13", "MA07 OA 16"],
}

CAMPOS_OBLIGATORIOS_OA = [
    "codigo",
    "curso",
    "eje_mineduc",
    "familia_principal",
    "subcampo",
    "familias_aprendizaje",
    "habilidades_transversales",
    "descripcion_oficial",
    "contenidos",
    "subhabilidades_evaluables",
    "indicadores_aprendizaje",
    "prerrequisitos_directos",
    "prerrequisitos_indirectos",
    "oa_retroceso_principal",
    "oa_retroceso_alternativos",
    "habilidades_fundamentales_ingreso",
    "oa_avance",
    "conexiones_verticales",
    "conexiones_horizontales",
    "conexiones_transversales",
    "errores_frecuentes",
    "rutas_retroceso_por_error",
    "preguntas_diagnostico",
    "ejercicios_reforzamiento",
    "justificacion_pedagogica",
    "fuente_oficial",
    "estado_validacion",
]


def _clave_orden_oa(codigo: str) -> tuple[int, int, str]:
    """Ordena códigos oficiales como 'MA01 OA 01' .. 'MA08 OA 17' numéricamente."""
    coincidencia = re.match(r"^MA(\d+)\s+OA\s+(\d+)$", str(codigo).strip())
    if coincidencia:
        return (int(coincidencia.group(1)), int(coincidencia.group(2)), str(codigo))
    return (99, 99, str(codigo))


def _unir_sin_duplicados(elementos: list[str]) -> list[str]:
    """Elimina duplicados y espacios vacíos manteniendo el orden de aparición."""
    resultado: list[str] = []
    vistos: set[str] = set()
    for item in elementos:
        texto = str(item).strip()
        if texto and texto not in vistos:
            vistos.add(texto)
            resultado.append(texto)
    return resultado


def _cargar_taxonomia() -> dict:
    """Lee la taxonomía oficial SIGRA desde JSON UTF-8."""
    if not RUTA_TAXONOMIA.exists():
        raise FileNotFoundError(f"No se encontró la taxonomía SIGRA: {RUTA_TAXONOMIA}")
    return json.loads(RUTA_TAXONOMIA.read_text(encoding="utf-8"))


def _cargar_familias() -> tuple[dict[str, dict], dict[str, dict]]:
    """Lee los 6 archivos de familias diagnósticas y recopila todos los OA únicos."""
    archivos = sorted(DIR_FAMILIAS.glob("familia_*.json"))
    if len(archivos) != 6:
        raise ValueError(f"Se esperaban 6 archivos en {DIR_FAMILIAS}, se encontraron {len(archivos)}.")

    datos_familias: dict[str, dict] = {}
    oas_por_codigo: dict[str, dict] = {}
    duplicados: list[str] = []

    for ruta in archivos:
        contenido = json.loads(ruta.read_text(encoding="utf-8"))
        familia_id = str(contenido["familia_id"]).strip()
        datos_familias[familia_id] = contenido

        for oa in contenido.get("oas", []):
            codigo = str(oa["codigo"]).strip()
            if codigo in oas_por_codigo:
                duplicados.append(codigo)
                continue
            oas_por_codigo[codigo] = dict(oa)

    if duplicados:
        raise ValueError(f"Se detectaron OA duplicados entre familias: {duplicados}")

    return datos_familias, oas_por_codigo


def _reciprocar_oa_avance(oas: dict[str, dict]) -> int:
    """Garantiza que si B depende de A, entonces A incluya a B en `oa_avance`.

    Devuelve la cantidad de enlaces inversos agregados durante la normalización.
    """
    agregados = 0
    for codigo, oa in oas.items():
        previos = list(oa.get("prerrequisitos_directos") or [])
        principal = oa.get("oa_retroceso_principal")
        if principal:
            previos.append(principal)

        for previo in _unir_sin_duplicados(previos):
            if previo in oas and previo != codigo:
                avance_previo = list(oas[previo].get("oa_avance") or [])
                if codigo not in avance_previo:
                    avance_previo.append(codigo)
                    oas[previo]["oa_avance"] = avance_previo
                    agregados += 1

    # Ordenamos deterministamente `oa_avance` en todos los OA.
    for oa in oas.values():
        avance_limpio = _unir_sin_duplicados(list(oa.get("oa_avance") or []))
        oa["oa_avance"] = sorted(avance_limpio, key=_clave_orden_oa)

    return agregados


def _construir_ruta_retroceso_simple(rutas_detalladas: dict, codigos_validos: set[str]) -> dict[str, str]:
    """Genera el alias `{codigo_error: oa_principal}` a partir de `rutas_retroceso_por_error`."""
    mapa_simple: dict[str, str] = {}
    for codigo_error, detalle in (rutas_detalladas or {}).items():
        if isinstance(detalle, dict):
            destino = detalle.get("principal")
        else:
            destino = detalle
        if isinstance(destino, str) and destino in codigos_validos:
            mapa_simple[str(codigo_error)] = destino
    return mapa_simple


def _enriquecer_con_alias(oas: dict[str, dict]) -> dict[str, dict]:
    """Preserva los 27 campos nativos SIGRA y agrega alias limpios compatibles."""
    codigos_validos = set(oas.keys())
    oas_ordenados: dict[str, dict] = {}

    for codigo in sorted(codigos_validos, key=_clave_orden_oa):
        oa = dict(oas[codigo])

        # Verificamos presencia de los 27 campos nativos.
        faltantes = [campo for campo in CAMPOS_OBLIGATORIOS_OA if campo not in oa]
        if faltantes:
            raise ValueError(f"Al OA {codigo} le faltan campos obligatorios: {faltantes}")

        habilidades = list(oa.get("habilidades_transversales") or [])
        previos_indispensables: list[str] = []
        if oa.get("oa_retroceso_principal"):
            previos_indispensables.append(str(oa["oa_retroceso_principal"]))
        previos_indispensables.extend(oa.get("prerrequisitos_directos") or [])
        previos_indispensables = _unir_sin_duplicados(previos_indispensables)

        # Alias limpios compatibles con los módulos de consulta y diagnóstico.
        oa["eje"] = oa["eje_mineduc"]
        oa["habilidad"] = habilidades[0] if habilidades else "Resolver problemas"
        oa["campo_principal"] = oa["familia_principal"]
        oa["campos_matematicos"] = list(oa.get("familias_aprendizaje") or [oa["familia_principal"]])
        oa["oa_previos_indispensables"] = previos_indispensables
        oa["oa_posteriores"] = list(oa.get("oa_avance") or [])
        oa["ruta_retroceso_por_error"] = _construir_ruta_retroceso_simple(
            oa.get("rutas_retroceso_por_error") or {},
            codigos_validos,
        )
        oa["tiene_banco_diagnostico"] = len(oa.get("preguntas_diagnostico") or []) >= 2

        oas_ordenados[codigo] = oa

    return oas_ordenados


def _construir_resumen_familias(taxonomia: dict, oas: dict[str, dict]) -> dict[str, dict]:
    """Arma el bloque `familias_sigra` con las 6 familias, 18 subcampos y conteos."""
    familias_tax = taxonomia.get("familias", {})
    resumen: dict[str, dict] = {}

    for fam_id in ORDEN_FAMILIAS:
        meta = familias_tax[fam_id]
        codigos_fam = [
            cod for cod, oa in oas.items() if oa["familia_principal"] == fam_id
        ]
        subcampos = list(meta["subcampos"])
        oas_por_subcampo = {
            sub: sum(1 for cod in codigos_fam if oas[cod]["subcampo"] == sub)
            for sub in subcampos
        }
        fundacionales = [
            cod for cod in codigos_fam if oas[cod]["oa_retroceso_principal"] is None
        ]

        resumen[fam_id] = {
            "id": fam_id,
            "nombre": meta["nombre"],
            "descripcion": meta["descripcion"],
            "subcampos": subcampos,
            "total_oas": len(codigos_fam),
            "oas_por_subcampo": oas_por_subcampo,
            "oas_fundacionales": fundacionales,
            "oas": codigos_fam,
        }

    return resumen


def _validar_referencias(oas: dict[str, dict]) -> list[str]:
    """Verifica que no existan referencias rotas ni autorreferencias en ningún campo."""
    validos = set(oas.keys())
    errores: list[str] = []

    for codigo, oa in oas.items():
        for campo in (
            "prerrequisitos_directos",
            "prerrequisitos_indirectos",
            "oa_retroceso_alternativos",
            "oa_avance",
            "oa_previos_indispensables",
            "oa_posteriores",
        ):
            for ref in oa.get(campo) or []:
                if ref not in validos or ref == codigo:
                    errores.append(f"{codigo}.{campo} -> referencia inválida '{ref}'")

        principal = oa.get("oa_retroceso_principal")
        if principal is not None and (principal not in validos or principal == codigo):
            errores.append(f"{codigo}.oa_retroceso_principal -> referencia inválida '{principal}'")

        for campo in ("conexiones_verticales", "conexiones_horizontales", "conexiones_transversales"):
            for conn in oa.get(campo) or []:
                destino = conn.get("oa_destino") if isinstance(conn, dict) else conn
                if destino not in validos or destino == codigo:
                    errores.append(f"{codigo}.{campo} -> destino inválido '{destino}'")

        for err in oa.get("errores_frecuentes") or []:
            for clave in ("oa_retroceso", "oa_retroceso_alternativo"):
                ref = err.get(clave)
                if ref is not None and (ref not in validos or ref == codigo):
                    errores.append(f"{codigo}.errores_frecuentes.{clave} -> referencia inválida '{ref}'")

        for cod_err, detalle in (oa.get("rutas_retroceso_por_error") or {}).items():
            if isinstance(detalle, dict):
                for subclave in ("principal", "alternativo"):
                    ref = detalle.get(subclave)
                    if ref is not None and (ref not in validos or ref == codigo):
                        errores.append(
                            f"{codigo}.rutas_retroceso_por_error.{cod_err}.{subclave} -> '{ref}'"
                        )

        for cod_err, ref in (oa.get("ruta_retroceso_por_error") or {}).items():
            if ref not in validos or ref == codigo:
                errores.append(f"{codigo}.ruta_retroceso_por_error.{cod_err} -> '{ref}'")

        for preg in oa.get("preguntas_diagnostico") or []:
            pid = preg.get("id", "sin_id")
            for info in (preg.get("errores_por_respuesta") or {}).values():
                if isinstance(info, dict):
                    ref = info.get("oa_retroceso")
                    if ref is not None and (ref not in validos or ref == codigo):
                        errores.append(f"{codigo}.preguntas.{pid}.oa_retroceso -> '{ref}'")

    for curso, lista_entrada in RUTAS_ENTRADA_POR_CURSO.items():
        if not (6 <= len(lista_entrada) <= 8):
            errores.append(f"rutas_entrada_por_curso[{curso}] debe tener entre 6 y 8 OA.")
        curso_esperado = 1 if curso == "1" else int(curso) - 1
        for cod in lista_entrada:
            if cod not in validos:
                errores.append(f"rutas_entrada_por_curso[{curso}] -> OA inexistente '{cod}'")
            elif oas[cod]["curso"] != curso_esperado:
                errores.append(
                    f"rutas_entrada_por_curso[{curso}] -> {cod} es de curso {oas[cod]['curso']}, "
                    f"se esperaba curso {curso_esperado}"
                )

    return errores


def _detectar_ciclos_dfs(oas: dict[str, dict]) -> list[list[str]]:
    """Ejecuta DFS sobre prerrequisitos directos, retroceso principal y alternativos."""
    estado: dict[str, int] = {}  # 0=no visitado, 1=en pila, 2=completado
    ciclos: list[list[str]] = []

    def dfs(nodo: str, camino: list[str]) -> None:
        estado[nodo] = 1
        ficha = oas[nodo]
        vecinos = list(ficha.get("prerrequisitos_directos") or [])
        if ficha.get("oa_retroceso_principal"):
            vecinos.append(str(ficha["oa_retroceso_principal"]))
        vecinos.extend(ficha.get("oa_retroceso_alternativos") or [])

        for vecino in _unir_sin_duplicados(vecinos):
            if vecino not in oas:
                continue
            if estado.get(vecino, 0) == 1:
                inicio = camino.index(vecino)
                ciclos.append(camino[inicio:] + [vecino])
            elif estado.get(vecino, 0) == 0:
                dfs(vecino, camino + [vecino])
        estado[nodo] = 2

    for codigo in sorted(oas.keys(), key=_clave_orden_oa):
        if estado.get(codigo, 0) == 0:
            dfs(codigo, [codigo])

    return ciclos


def _validar_aislados_y_fundacionales(oas: dict[str, dict]) -> tuple[list[str], list[str], list[str]]:
    """Comprueba 0 OA aislados y 100% de alcance a un OA fundacional por retroceso principal."""
    grado = {cod: 0 for cod in oas}
    for cod, oa in oas.items():
        vecinos: list[str] = []
        vecinos.extend(oa.get("prerrequisitos_directos") or [])
        vecinos.extend(oa.get("prerrequisitos_indirectos") or [])
        vecinos.extend(oa.get("oa_retroceso_alternativos") or [])
        vecinos.extend(oa.get("oa_avance") or [])
        if oa.get("oa_retroceso_principal"):
            vecinos.append(str(oa["oa_retroceso_principal"]))

        for v in _unir_sin_duplicados(vecinos):
            if v in oas and v != cod:
                grado[cod] += 1
                grado[v] += 1

    aislados = [cod for cod, g in grado.items() if g == 0]
    fundacionales = [cod for cod, oa in oas.items() if oa.get("oa_retroceso_principal") is None]
    sin_alcance: list[str] = []

    for cod in oas:
        actual = cod
        visitados: set[str] = set()
        while True:
            if actual in visitados:
                sin_alcance.append(f"{cod} (ciclo en retroceso principal)")
                break
            visitados.add(actual)
            siguiente = oas[actual].get("oa_retroceso_principal")
            if siguiente is None:
                habilidades_ingreso = oas[actual].get("habilidades_fundamentales_ingreso") or []
                if not habilidades_ingreso:
                    sin_alcance.append(f"{cod} (fundacional {actual} sin habilidades_fundamentales_ingreso)")
                break
            if siguiente not in oas:
                sin_alcance.append(f"{cod} (destino inexistente {siguiente})")
                break
            actual = siguiente

    return aislados, fundacionales, sin_alcance


def construir_mapa_global() -> dict:
    """Ejecuta el flujo completo de consolidación, validación y escritura de mapa_global.json."""
    taxonomia = _cargar_taxonomia()
    _, oas_crudos = _cargar_familias()

    # 1. Validación de cobertura 182/182 respecto a la taxonomía oficial SIGRA.
    esperados = set(taxonomia.get("asignacion_oas", {}).keys())
    cargados = set(oas_crudos.keys())
    if len(cargados) != 182 or cargados != esperados:
        faltantes = sorted(esperados - cargados)
        sobrantes = sorted(cargados - esperados)
        raise ValueError(
            f"Cobertura inválida: {len(cargados)}/182 OA. "
            f"Faltantes={faltantes[:10]}, Sobrantes={sobrantes[:10]}"
        )

    # 2. Reciprocación de oa_avance y adición de alias limpios compatibles.
    enlaces_reciprocados = _reciprocar_oa_avance(oas_crudos)
    oas = _enriquecer_con_alias(oas_crudos)
    familias_sigra = _construir_resumen_familias(taxonomia, oas)

    # 3. Validaciones estrictas de grafo y banco diagnóstico.
    errores_refs = _validar_referencias(oas)
    if errores_refs:
        raise ValueError(f"Se encontraron {len(errores_refs)} referencias rotas: {errores_refs[:10]}")

    ciclos = _detectar_ciclos_dfs(oas)
    if ciclos:
        raise ValueError(f"Se detectaron {len(ciclos)} ciclos globales: {ciclos[:5]}")

    aislados, fundacionales, sin_alcance = _validar_aislados_y_fundacionales(oas)
    if aislados:
        raise ValueError(f"Se detectaron OA aislados: {aislados}")
    if sin_alcance:
        raise ValueError(f"OA que no alcanzan aprendizaje fundacional: {sin_alcance[:10]}")

    oas_pocas_preguntas = [
        cod for cod, oa in oas.items() if len(oa.get("preguntas_diagnostico") or []) < 2
    ]
    if oas_pocas_preguntas:
        raise ValueError(f"OA con menos de 2 preguntas diagnósticas: {oas_pocas_preguntas[:10]}")

    total_preguntas = sum(len(oa.get("preguntas_diagnostico") or []) for oa in oas.values())
    total_transversales = sum(len(oa.get("conexiones_transversales") or []) for oa in oas.values())
    estados: dict[str, int] = {}
    for oa in oas.values():
        est = str(oa.get("estado_validacion"))
        estados[est] = estados.get(est, 0) + 1

    mapa_global = {
        "version": "3.0",
        "nombre_mapa": "Mapa de Progresión Curricular SIGRA",
        "fuente_oficial": taxonomia["fuente_oficial"],
        "justificacion_clasificacion": taxonomia["justificacion_clasificacion"],
        "ejes_oficiales_mineduc": taxonomia["ejes_oficiales_mineduc"],
        "habilidades_transversales_mineduc": taxonomia["habilidades_transversales_mineduc"],
        "familias_sigra": familias_sigra,
        "rutas_entrada_por_curso": RUTAS_ENTRADA_POR_CURSO,
        "resumen_global": {
            "total_oas": len(oas),
            "total_familias": len(familias_sigra),
            "total_subcampos": sum(len(f["subcampos"]) for f in familias_sigra.values()),
            "total_preguntas_diagnostico": total_preguntas,
            "total_oas_fundacionales": len(fundacionales),
            "total_conexiones_transversales": total_transversales,
            "enlaces_oa_avance_reciprocados": enlaces_reciprocados,
            "oas_por_estado_validacion": estados,
            "referencias_rotas": 0,
            "ciclos_detectados": 0,
            "oas_aislados": 0,
        },
        "oas": oas,
    }

    texto_json = json.dumps(mapa_global, ensure_ascii=False, indent=2) + "\n"

    # 4. Verificación estricta de ausencia de terminología heredada obsoleta.
    termino_obsoleto = "re" + "am"
    if termino_obsoleto in texto_json.lower():
        raise ValueError("Se detectó terminología obsoleta en mapa_global.json.")

    SALIDA_GLOBAL.write_text(texto_json, encoding="utf-8")
    return mapa_global


def main() -> None:
    """Punto de entrada CLI para regenerar y auditar mapa_global.json."""
    mapa = construir_mapa_global()
    resumen = mapa["resumen_global"]

    print("=== Mapa de Progresión Curricular SIGRA v3.0 ===")
    print(f"Archivo generado: {SALIDA_GLOBAL}")
    print(f"Total OA consolidados: {resumen['total_oas']}/182")
    print(f"Familias Diagnósticas: {resumen['total_familias']} ({resumen['total_subcampos']} subcampos)")
    for fam_id, fam in mapa["familias_sigra"].items():
        print(f"  - {fam['nombre']} ({fam_id}): {fam['total_oas']} OA")
    print(f"Preguntas diagnósticas totales: {resumen['total_preguntas_diagnostico']} (>= 2 por OA)")
    print(f"OA fundacionales: {resumen['total_oas_fundacionales']} (100% de OA alcanzan un fundacional)")
    print(f"Conexiones transversales: {resumen['total_conexiones_transversales']}")
    print(f"Enlaces oa_avance reciprocados: {resumen['enlaces_oa_avance_reciprocados']}")
    print(f"Estados de validación: {resumen['oas_por_estado_validacion']}")
    print("Invariantes: 0 referencias rotas | 0 ciclos DFS | 0 OA aislados | 0 términos obsoletos")


if __name__ == "__main__":
    main()
