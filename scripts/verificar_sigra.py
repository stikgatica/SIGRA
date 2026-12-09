"""Verificador reproducible de SIGRA 2.0 (Git, secretos, pytest y Docker opcional)."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

PATRONES_SECRETO = [
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
    re.compile(r"sk-[0-9A-Za-z]{16,}"),
    re.compile(r"-----BEGIN\s+[A-Z ]*PRIVATE KEY-----"),
]

EXCLUIR_ESCANEO = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "vectorstore", "logs"}


def _ejecutar(cmd: list[str]) -> tuple[int, str]:
    proc = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True)
    salida = (proc.stdout + "\n" + proc.stderr).strip()
    return proc.returncode, salida


def verificar_secretos() -> list[str]:
    """Busca claves reales accidentales en archivos del proyecto (ignorando claves ficticias de test)."""
    hallazgos: list[str] = []
    for ruta in RAIZ.rglob("*"):
        if any(parte in EXCLUIR_ESCANEO for parte in ruta.parts) or not ruta.is_file():
            continue
        if ruta.name == ".env":
            hallazgos.append(f"Archivo .env presente en el directorio (verificar que no esté en Git): {ruta.name}")
            continue
        if ruta.suffix.lower() not in {".py", ".md", ".yaml", ".yml", ".html", ".txt", ".json", ".example"}:
            continue
        texto = ruta.read_text(encoding="utf-8", errors="ignore")
        for patron in PATRONES_SECRETO:
            for coincidencia in patron.findall(texto):
                if "Fake" in coincidencia or "Ficticia" in coincidencia:
                    continue
                hallazgos.append(f"Posible secreto en {ruta.relative_to(RAIZ)}")
    return hallazgos


def verificar_docker() -> tuple[bool, str]:
    """Comprueba contenedores activos y endpoints locales si Docker está corriendo."""
    code, salida = _ejecutar(["docker", "compose", "ps"])
    if code != 0:
        return False, f"Docker no disponible o sin contenedores activos: {salida}"

    detalles = [salida]
    for nombre, url in [("API", "http://127.0.0.1:8000/salud"), ("Interfaz", "http://127.0.0.1:8080/salud")]:
        try:
            with urllib.request.urlopen(url, timeout=5) as resp:
                detalles.append(f"{nombre} ({url}) -> HTTP {resp.status}")
        except Exception as exc:
            return False, f"Fallo al consultar {nombre} ({url}): {exc}"
    return True, "\n".join(detalles)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verificador técnico de SIGRA 2.0")
    parser.add_argument("--con-docker", action="store_true", help="Verifica también los contenedores Docker en ejecución.")
    args = parser.parse_args()

    print("=== Verificador técnico SIGRA 2.0 ===")
    _, commit = _ejecutar(["git", "rev-parse", "--short", "HEAD"])
    print(f"Commit actual: {commit or 'sin commit'}")

    code_env, tracked_env = _ejecutar(["git", "ls-files", ".env"])
    if code_env == 0 and tracked_env.strip():
        print("FALLO: .env está rastreado por Git.")
        return 1
    print("OK: .env no está rastreado por Git.")

    hallazgos = verificar_secretos()
    if hallazgos:
        print("ALERTA de posibles secretos:")
        for item in hallazgos:
            print(f"  - {item}")
        return 1
    print("OK: Sin secretos reales detectados en archivos del proyecto.")

    code_tests, salida_tests = _ejecutar([sys.executable, "-m", "pytest", "-q"])
    print(f"Pytest:\n{salida_tests}")
    if code_tests != 0:
        return 1

    if args.con_docker:
        ok_docker, detalle_docker = verificar_docker()
        print(f"Docker:\n{detalle_docker}")
        if not ok_docker:
            return 1

    print("\nNota: esta verificación automática apoya la preparación, pero no sustituye la evaluación del instructor ni la demostración en vivo.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
