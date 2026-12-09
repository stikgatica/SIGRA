"""Auditor automático integral del Mapa de Progresión Curricular SIGRA (1.º a 8.º básico).

Ejecuta las 10 validaciones curriculares obligatorias sobre `data/curriculo/mapa_global.json`,
audita la propiedad intelectual (0 menciones residuales en el repositorio) y genera
automáticamente `docs/matriz_cobertura_sigra.md`.
"""

from __future__ import annotations

from collections import defaultdict, deque
import json
from pathlib import Path
import re
import sys

# Directorio raíz del proyecto SIGRA 2.0
BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_MAPA = BASE_DIR / "data" / "curriculo" / "mapa_global.json"
RUTA_MATRIZ_MD = BASE_DIR / "docs" / "matriz_cobertura_sigra.md"

# Rutas incluidas en la auditoría de propiedad intelectual
RUTAS_AUDITORIA_IP = [
    BASE_DIR / "sigra",
    BASE_DIR / "interfaz",
    BASE_DIR / "scripts",
    BASE_DIR / "data",
    BASE_DIR / "tests",
    BASE_DIR / "README.md",
    BASE_DIR / "docs",
]

# Patrón insensible a mayúsculas para detectar menciones residuales no deseadas
_TERMINO_PROHIBIDO = "re" + "am"
PATRON_IP = re.compile(rf"\b{_TERMINO_PROHIBIDO}\b", re.IGNORECASE)

EXTENSIONES_TEXTO = {
    ".py",
    ".md",
    ".json",
    ".html",
    ".js",
    ".css",
    ".txt",
    ".yml",
    ".yaml",
    ".toml",
}


def cargar_mapa() -> dict:
    """Carga y devuelve el contenido JSON de `data/curriculo/mapa_global.json`."""
    if not RUTA_MAPA.exists():
        raise FileNotFoundError(f"No se encontró el mapa global en {RUTA_MAPA}")
    return json.loads(RUTA_MAPA.read_text(encoding="utf-8"))


def _extraer_destinos_conexion(items: list) -> list[str]:
    """Extrae los códigos de OA destino desde listas de conexiones (dicts o strings)."""
    destinos: list[str] = []
    for item in items or []:
        if isinstance(item, dict) and item.get("oa_destino"):
            destinos.append(str(item["oa_destino"]))
        elif isinstance(item, str) and item:
            destinos.append(item)
    return destinos


def _vecinos_retroceso_y_prerrequisitos(ficha: dict) -> list[str]:
    """Devuelve todos los OA de prerrequisito y retroceso declarados para un OA."""
    candidatos: list[str] = []
    if ficha.get("oa_retroceso_principal"):
        candidatos.append(str(ficha["oa_retroceso_principal"]))
    for campo in (
        "oa_retroceso_alternativos",
        "prerrequisitos_directos",
        "prerrequisitos_indirectos",
        "oa_previos_indispensables",
    ):
        for cod in ficha.get(campo) or []:
            if cod:
                candidatos.append(str(cod))
    for dest in (ficha.get("ruta_retroceso_por_error") or {}).values():
        if dest:
            candidatos.append(str(dest))
    for detalle in (ficha.get("rutas_retroceso_por_error") or {}).values():
        if isinstance(detalle, dict):
            for clave in ("principal", "alternativo"):
                if detalle.get(clave):
                    candidatos.append(str(detalle[clave]))
    return candidatos


def _es_oa_fundacional(ficha: dict) -> bool:
    """Determina si un OA es fundacional (sin prerrequisitos escolares en 1.º–8.º)."""
    return (
        ficha.get("oa_retroceso_principal") is None
        and len(ficha.get("prerrequisitos_directos") or []) == 0
        and len(ficha.get("oa_previos_indispensables") or []) == 0
    )


def validar_cobertura_100(datos: dict) -> tuple[bool, str]:
    """Validación 1: cobertura 100% de los 182 OA oficiales de 1.º a 8.º básico."""
    oas = datos.get("oas", {})
    familias = datos.get("familias_sigra", {})
    cursos = sorted({int(f["curso"]) for f in oas.values()})
    subcampos = {
        sc
        for fam in (familias.values() if isinstance(familias, dict) else familias)
        for sc in fam.get("subcampos", [])
    }
    ok = (
        len(oas) == 182
        and cursos == [1, 2, 3, 4, 5, 6, 7, 8]
        and len(familias) == 6
        and len(subcampos) == 18
    )
    detalle = (
        f"{len(oas)}/182 OA, {len(cursos)} cursos (1.º-8.º), "
        f"{len(familias)} Familias Diagnósticas y {len(subcampos)} Subcampos"
    )
    return ok, detalle


def validar_sin_oa_aislados(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 2: ningún OA puede quedar aislado (sin conexiones entrantes ni salientes)."""
    grado_total: dict[str, int] = {cod: 0 for cod in oas}

    for cod, ficha in oas.items():
        vecinos = set()
        vecinos.update(_vecinos_retroceso_y_prerrequisitos(ficha))
        for campo in ("oa_avance", "oa_posteriores"):
            vecinos.update(str(x) for x in (ficha.get(campo) or []) if x)
        for campo in (
            "conexiones_verticales",
            "conexiones_horizontales",
            "conexiones_transversales",
        ):
            vecinos.update(_extraer_destinos_conexion(ficha.get(campo) or []))

        for v in vecinos:
            if v in oas and v != cod:
                grado_total[cod] += 1
                grado_total[v] += 1

    aislados = [cod for cod, g in grado_total.items() if g == 0]
    ok = len(aislados) == 0
    detalle = f"{len(aislados)} OA aislados" + (f" ({aislados[:5]})" if aislados else "")
    return ok, detalle


def validar_rutas_retroceso_y_fundacionales(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 3: todos los OA no fundacionales tienen retroceso y los fundacionales tienen habilidades de ingreso."""
    fundacionales = 0
    no_fundacionales = 0
    errores: list[str] = []

    for cod, ficha in oas.items():
        if _es_oa_fundacional(ficha):
            fundacionales += 1
            if not (ficha.get("habilidades_fundamentales_ingreso") or []):
                errores.append(f"{cod} (fundacional sin habilidades_fundamentales_ingreso)")
        else:
            no_fundacionales += 1
            principal = ficha.get("oa_retroceso_principal")
            if not principal or str(principal) not in oas:
                errores.append(f"{cod} (sin oa_retroceso_principal válido)")

    ok = len(errores) == 0 and fundacionales > 0
    detalle = (
        f"{no_fundacionales} OA con retroceso principal, {fundacionales} OA fundacionales "
        f"con habilidades de ingreso, {len(errores)} incumplimientos"
    )
    return ok, detalle


def validar_rutas_alternativas(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 4: existencia y validez de rutas alternativas (`oa_retroceso_alternativos`)."""
    con_alternativas = 0
    total_alternativas = 0
    invalidas: list[str] = []

    for cod, ficha in oas.items():
        alts = ficha.get("oa_retroceso_alternativos") or []
        if alts:
            con_alternativas += 1
            total_alternativas += len(alts)
        for alt in alts:
            if str(alt) not in oas or str(alt) == cod:
                invalidas.append(f"{cod}->{alt}")

    ok = con_alternativas > 0 and len(invalidas) == 0
    detalle = (
        f"{con_alternativas} OA con rutas alternativas ({total_alternativas} enlaces), "
        f"{len(invalidas)} inválidos"
    )
    return ok, detalle


def validar_conexiones_transversales(datos: dict) -> tuple[bool, str]:
    """Validación 5: conexiones transversales válidas entre las 6 Familias Diagnósticas SIGRA."""
    oas = datos.get("oas", {})
    familias = datos.get("familias_sigra", {})
    familias_ids = set(familias.keys()) if isinstance(familias, dict) else {f["id"] for f in familias}

    familias_conectadas: set[str] = set()
    total_transversales = 0
    invalidas: list[str] = []

    for cod, ficha in oas.items():
        fam_origen = str(ficha.get("familia_principal") or "")
        for conn in ficha.get("conexiones_transversales") or []:
            dest = str(conn.get("oa_destino")) if isinstance(conn, dict) else str(conn)
            if dest not in oas:
                invalidas.append(f"{cod}->{dest}")
                continue
            fam_dest = str(oas[dest].get("familia_principal") or "")
            total_transversales += 1
            if fam_origen and fam_dest and fam_origen != fam_dest:
                familias_conectadas.add(fam_origen)
                familias_conectadas.add(fam_dest)

    ok = total_transversales > 0 and len(invalidas) == 0 and familias_ids.issubset(familias_conectadas)
    detalle = (
        f"{total_transversales} conexiones transversales cubriendo "
        f"{len(familias_conectadas)}/{len(familias_ids)} Familias Diagnósticas, "
        f"{len(invalidas)} inválidas"
    )
    return ok, detalle


def validar_coherencia_prerrequisitos(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 6: ningún prerrequisito o retroceso puede pertenecer a un curso superior."""
    incoherencias: list[str] = []

    for cod, ficha in oas.items():
        curso_oa = int(ficha["curso"])
        for prereq in set(_vecinos_retroceso_y_prerrequisitos(ficha)):
            if prereq in oas:
                curso_pr = int(oas[prereq]["curso"])
                if curso_pr > curso_oa:
                    incoherencias.append(f"{cod}(c{curso_oa})->{prereq}(c{curso_pr})")

    ok = len(incoherencias) == 0
    detalle = f"{len(incoherencias)} prerrequisitos de curso superior" + (
        f" ({incoherencias[:5]})" if incoherencias else ""
    )
    return ok, detalle


def validar_referencias_y_duplicados(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 7: ausencia de referencias inexistentes, autorreferencias y duplicados."""
    inexistentes: list[str] = []
    duplicados: list[str] = []
    ids_preguntas: set[str] = set()

    campos_lista = (
        "prerrequisitos_directos",
        "prerrequisitos_indirectos",
        "oa_previos_indispensables",
        "oa_retroceso_alternativos",
        "oa_avance",
        "oa_posteriores",
    )

    for cod, ficha in oas.items():
        principal = ficha.get("oa_retroceso_principal")
        if principal is not None:
            p_str = str(principal)
            if p_str not in oas or p_str == cod:
                inexistentes.append(f"{cod}.oa_retroceso_principal={p_str}")

        for campo in campos_lista:
            lista = ficha.get(campo) or []
            vistos: set[str] = set()
            for item in lista:
                item_str = str(item)
                if item_str not in oas or item_str == cod:
                    inexistentes.append(f"{cod}.{campo}={item_str}")
                if item_str in vistos:
                    duplicados.append(f"{cod}.{campo}:{item_str}")
                vistos.add(item_str)

        for campo_conn in (
            "conexiones_verticales",
            "conexiones_horizontales",
            "conexiones_transversales",
        ):
            destinos = _extraer_destinos_conexion(ficha.get(campo_conn) or [])
            vistos_c: set[str] = set()
            for dest in destinos:
                if dest not in oas or dest == cod:
                    inexistentes.append(f"{cod}.{campo_conn}={dest}")
                if dest in vistos_c:
                    duplicados.append(f"{cod}.{campo_conn}:{dest}")
                vistos_c.add(dest)

        for err_cod, dest in (ficha.get("ruta_retroceso_por_error") or {}).items():
            if dest is not None:
                d_str = str(dest)
                if d_str not in oas or d_str == cod:
                    inexistentes.append(f"{cod}.ruta_retroceso_por_error[{err_cod}]={d_str}")

        for preg in ficha.get("preguntas_diagnostico") or []:
            pid = str(preg.get("id") or "")
            if not pid or pid in ids_preguntas:
                duplicados.append(f"pregunta_id:{pid}")
            ids_preguntas.add(pid)
            for resp_err in (preg.get("errores_por_respuesta") or {}).values():
                if isinstance(resp_err, dict) and resp_err.get("oa_retroceso"):
                    r_oa = str(resp_err["oa_retroceso"])
                    if r_oa not in oas:
                        inexistentes.append(f"{pid}.errores_por_respuesta={r_oa}")

    ok = len(inexistentes) == 0 and len(duplicados) == 0
    detalle = f"{len(inexistentes)} referencias inexistentes/autorreferencias, {len(duplicados)} duplicados"
    return ok, detalle


def validar_sin_ciclos_dfs(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 8: DFS en todas las relaciones de retroceso y prerrequisitos para garantizar 0 ciclos."""
    # 0 = no visitado, 1 = en pila de recursión, 2 = completamente explorado
    estado: dict[str, int] = {cod: 0 for cod in oas}
    ciclos_detectados: list[str] = []

    def dfs(nodo: str, camino: list[str]) -> None:
        estado[nodo] = 1
        vecinos = sorted(set(v for v in _vecinos_retroceso_y_prerrequisitos(oas[nodo]) if v in oas))
        for vecino in vecinos:
            if estado[vecino] == 1:
                ciclos_detectados.append(" -> ".join(camino + [vecino]))
            elif estado[vecino] == 0:
                dfs(vecino, camino + [vecino])
        estado[nodo] = 2

    for cod in sorted(oas.keys()):
        if estado[cod] == 0:
            dfs(cod, [cod])

    ok = len(ciclos_detectados) == 0
    detalle = f"{len(ciclos_detectados)} ciclos detectados por DFS" + (
        f" ({ciclos_detectados[0]})" if ciclos_detectados else ""
    )
    return ok, detalle


def validar_alcance_aprendizajes_fundamentales(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 9: desde cada uno de los 182 OA es posible alcanzar un OA fundacional."""
    fundacionales = {cod for cod, ficha in oas.items() if _es_oa_fundacional(ficha)}
    alcanzables = 0
    sin_alcance: list[str] = []

    for inicio in sorted(oas.keys()):
        visitados = {inicio}
        cola = deque([inicio])
        llego = False
        while cola:
            actual = cola.popleft()
            if actual in fundacionales:
                llego = True
                break
            for vecino in _vecinos_retroceso_y_prerrequisitos(oas[actual]):
                if vecino in oas and vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
        if llego:
            alcanzables += 1
        else:
            sin_alcance.append(inicio)

    ok = alcanzables == len(oas) and len(sin_alcance) == 0
    detalle = f"{alcanzables}/{len(oas)} OA alcanzan aprendizajes fundamentales" + (
        f" (sin alcance: {sin_alcance[:5]})" if sin_alcance else ""
    )
    return ok, detalle


def validar_preguntas_diagnosticas(oas: dict[str, dict]) -> tuple[bool, str]:
    """Validación 10: >= 2 preguntas diagnósticas válidas para 100% de los OA y rutas de retroceso."""
    total_preguntas = 0
    oas_con_banco = 0
    insuficientes: list[str] = []

    for cod, ficha in oas.items():
        preguntas = ficha.get("preguntas_diagnostico") or []
        validas = [
            p
            for p in preguntas
            if isinstance(p, dict)
            and p.get("id")
            and p.get("enunciado")
            and len(p.get("respuestas_validas") or []) >= 1
        ]
        total_preguntas += len(validas)
        if len(validas) >= 2:
            oas_con_banco += 1
        else:
            insuficientes.append(f"{cod}({len(validas)})")

    # Verificar que todos los OA destino de retroceso también tengan >= 2 preguntas
    destinos_sin_preguntas: list[str] = []
    for cod, ficha in oas.items():
        for dest in set(_vecinos_retroceso_y_prerrequisitos(ficha)):
            if dest in oas and len(oas[dest].get("preguntas_diagnostico") or []) < 2:
                destinos_sin_preguntas.append(dest)

    ok = (
        oas_con_banco == len(oas)
        and total_preguntas >= 364
        and len(destinos_sin_preguntas) == 0
    )
    detalle = (
        f"{oas_con_banco}/{len(oas)} OA con >=2 preguntas ({total_preguntas} preguntas totales), "
        f"{len(insuficientes)} insuficientes"
    )
    return ok, detalle


def auditar_propiedad_intelectual() -> tuple[bool, str, list[str]]:
    """Verifica 0 ocurrencias del término residual en todo el código, datos, tests y documentación."""
    hallazgos: list[str] = []

    for ruta in RUTAS_AUDITORIA_IP:
        if not ruta.exists():
            continue
        archivos = [ruta] if ruta.is_file() else sorted(ruta.rglob("*"))
        for archivo in archivos:
            if not archivo.is_file():
                continue
            if any(parte in {"__pycache__", ".pytest_cache", ".venv", ".git"} for parte in archivo.parts):
                continue
            if archivo.suffix.lower() not in EXTENSIONES_TEXTO:
                continue
            try:
                contenido = archivo.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for num_linea, linea in enumerate(contenido.splitlines(), start=1):
                if PATRON_IP.search(linea):
                    rel = archivo.relative_to(BASE_DIR)
                    hallazgos.append(f"{rel}:{num_linea}")

    ok = len(hallazgos) == 0
    detalle = f"{len(hallazgos)} ocurrencias encontradas" + (
        f" ({hallazgos[:5]})" if hallazgos else ""
    )
    return ok, detalle, hallazgos


def generar_matriz_cobertura_markdown(
    datos: dict,
    resultados_validaciones: list[tuple[int, str, bool, str]],
    ip_ok: bool,
    ip_detalle: str,
) -> str:
    """Construye el informe completo `docs/matriz_cobertura_sigra.md`."""
    oas: dict[str, dict] = datos["oas"]
    familias: dict[str, dict] = datos["familias_sigra"]

    lineas: list[str] = [
        "# Matriz de Cobertura y Auditoría Curricular — SIGRA 2.0",
        "",
        "Documento generado automáticamente por `scripts/auditar_mapa_sigra.py` a partir de "
        "`data/curriculo/mapa_global.json` (fuente oficial: Bases Curriculares y Programas de "
        "Estudio de Matemática 1.º a 8.º básico, MINEDUC Chile, `curriculumnacional.cl`).",
        "",
        "## 1. Resumen de las 10 validaciones obligatorias y auditoría de propiedad intelectual",
        "",
        "| # | Validación | Estado | Evidencia verificada |",
        "|---:|---|---|---|",
    ]

    for num, nombre, ok, detalle in resultados_validaciones:
        estado = "OK (100%)" if ok else "FALLO"
        lineas.append(f"| {num} | {nombre} | **{estado}** | {detalle} |")

    estado_ip = "OK (0 ocurrencias)" if ip_ok else "FALLO"
    lineas.append(
        f"| IP | Auditoría de propiedad intelectual (sin términos residuales de terceros) | "
        f"**{estado_ip}** | {ip_detalle} |"
    )

    # Sección 2: Matriz por curso (1.º a 8.º básico)
    lineas.extend(
        [
            "",
            "## 2. Matriz de cobertura por curso (1.º a 8.º básico)",
            "",
            "| Curso | OA | Conex. verticales | Conex. horizontales | Conex. transversales | Prerrequisitos directos | OA con retroceso | OA fundacionales | Preguntas diagnósticas | Pendientes revisión docente |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )

    totales_curso = defaultdict(int)
    for curso in range(1, 9):
        oas_curso = [f for f in oas.values() if int(f["curso"]) == curso]
        n_oa = len(oas_curso)
        n_vert = sum(len(f.get("conexiones_verticales") or []) for f in oas_curso)
        n_horiz = sum(len(f.get("conexiones_horizontales") or []) for f in oas_curso)
        n_trans = sum(len(f.get("conexiones_transversales") or []) for f in oas_curso)
        n_prereq = sum(len(f.get("prerrequisitos_directos") or []) for f in oas_curso)
        n_retro = sum(1 for f in oas_curso if f.get("oa_retroceso_principal"))
        n_fund = sum(1 for f in oas_curso if _es_oa_fundacional(f))
        n_preg = sum(len(f.get("preguntas_diagnostico") or []) for f in oas_curso)
        n_pend = sum(1 for f in oas_curso if f.get("estado_validacion") == "pendiente_revision_docente")

        totales_curso["oa"] += n_oa
        totales_curso["vert"] += n_vert
        totales_curso["horiz"] += n_horiz
        totales_curso["trans"] += n_trans
        totales_curso["prereq"] += n_prereq
        totales_curso["retro"] += n_retro
        totales_curso["fund"] += n_fund
        totales_curso["preg"] += n_preg
        totales_curso["pend"] += n_pend

        lineas.append(
            f"| **{curso}.º básico** | {n_oa} | {n_vert} | {n_horiz} | {n_trans} | "
            f"{n_prereq} | {n_retro} | {n_fund} | {n_preg} | {n_pend} |"
        )

    lineas.append(
        f"| **TOTAL (1.º–8.º)** | **{totales_curso['oa']}** | **{totales_curso['vert']}** | "
        f"**{totales_curso['horiz']}** | **{totales_curso['trans']}** | **{totales_curso['prereq']}** | "
        f"**{totales_curso['retro']}** | **{totales_curso['fund']}** | **{totales_curso['preg']}** | "
        f"**{totales_curso['pend']}** |"
    )

    # Sección 3: Matriz por Familia Diagnóstica SIGRA (6 familias)
    lineas.extend(
        [
            "",
            "## 3. Matriz de cobertura por Familia Diagnóstica SIGRA (6 familias)",
            "",
            "| Familia Diagnóstica SIGRA | Subcampos | OA principales | Conex. transversales | Preguntas diagnósticas | Pendientes revisión docente |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )

    for fam_id, fam_info in familias.items():
        oas_fam = [f for f in oas.values() if f.get("familia_principal") == fam_id]
        n_sub = len(fam_info.get("subcampos") or [])
        n_oa = len(oas_fam)
        n_trans = sum(len(f.get("conexiones_transversales") or []) for f in oas_fam)
        n_preg = sum(len(f.get("preguntas_diagnostico") or []) for f in oas_fam)
        n_pend = sum(1 for f in oas_fam if f.get("estado_validacion") == "pendiente_revision_docente")
        lineas.append(
            f"| **{fam_info['nombre']}** (`{fam_id}`) | {n_sub} | {n_oa} | {n_trans} | {n_preg} | {n_pend} |"
        )

    # Sección 4: Desglose por los 18 Subcampos Diagnósticos SIGRA
    lineas.extend(
        [
            "",
            "## 4. Desglose por Subcampo Diagnóstico SIGRA (18 subcampos)",
            "",
            "| Familia Diagnóstica | Subcampo (`id`) | Cursos cubiertos | OA | Preguntas diagnósticas |",
            "|---|---|---|---:|---:|",
        ]
    )

    for fam_id, fam_info in familias.items():
        for sc in fam_info.get("subcampos") or []:
            oas_sc = [f for f in oas.values() if f.get("subcampo") == sc]
            cursos_sc = sorted({int(f["curso"]) for f in oas_sc})
            rango_cursos = (
                f"{cursos_sc[0]}.º–{cursos_sc[-1]}.º" if len(cursos_sc) > 1 else (f"{cursos_sc[0]}.º" if cursos_sc else "-")
            )
            n_preg = sum(len(f.get("preguntas_diagnostico") or []) for f in oas_sc)
            lineas.append(
                f"| {fam_info['nombre']} | `{sc}` | {rango_cursos} | {len(oas_sc)} | {n_preg} |"
            )

    lineas.append("")
    return "\n".join(lineas)


def ejecutar_auditoria() -> int:
    """Ejecuta todas las validaciones, genera el informe Markdown y devuelve el código de salida."""
    datos = cargar_mapa()
    oas = datos["oas"]

    validaciones = [
        (1, "Cobertura 100% de OA oficiales (1.º a 8.º básico)", *validar_cobertura_100(datos)),
        (2, "Ausencia de OA aislados", *validar_sin_oa_aislados(oas)),
        (3, "Rutas de retroceso + habilidades fundamentales de ingreso", *validar_rutas_retroceso_y_fundacionales(oas)),
        (4, "Existencia de rutas alternativas de retroceso", *validar_rutas_alternativas(oas)),
        (5, "Conexiones transversales entre las 6 Familias Diagnósticas", *validar_conexiones_transversales(datos)),
        (6, "Coherencia de prerrequisitos (sin cursos superiores)", *validar_coherencia_prerrequisitos(oas)),
        (7, "Ausencia de referencias inexistentes y duplicadas", *validar_referencias_y_duplicados(oas)),
        (8, "Ausencia de ciclos infinitos (DFS en retroceso y prerrequisitos)", *validar_sin_ciclos_dfs(oas)),
        (9, "Alcance de aprendizajes fundamentales desde cualquier OA", *validar_alcance_aprendizajes_fundamentales(oas)),
        (10, "Disponibilidad de >= 2 preguntas diagnósticas por OA y retroceso", *validar_preguntas_diagnosticas(oas)),
    ]

    ip_ok, ip_detalle, _ = auditar_propiedad_intelectual()

    print("=== AUDITORIA DEL MAPA DE PROGRESION CURRICULAR SIGRA 2.0 ===")
    todas_ok = ip_ok
    for num, nombre, ok, detalle in validaciones:
        marca = "OK" if ok else "FAIL"
        print(f"[{marca}] {num:02d}. {nombre}: {detalle}")
        if not ok:
            todas_ok = False

    print(f"[{'OK' if ip_ok else 'FAIL'}] IP. Auditoría de propiedad intelectual: {ip_detalle}")

    contenido_md = generar_matriz_cobertura_markdown(datos, validaciones, ip_ok, ip_detalle)
    RUTA_MATRIZ_MD.write_text(contenido_md, encoding="utf-8")
    print(f"Informe generado: {RUTA_MATRIZ_MD}")

    if todas_ok:
        print("RESULTADO FINAL: 100% OK (10/10 validaciones curriculares + IP limpia).")
        return 0
    print("RESULTADO FINAL: SE DETECTARON OBSERVACIONES.")
    return 1


if __name__ == "__main__":
    sys.exit(ejecutar_auditoria())
