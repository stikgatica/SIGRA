# README — SIGRA 2.0 (Evaluación Diagnóstica Adaptativa de Matemática, 1.º a 8.º básico)

**SIGRA 2.0 (Sistema Inteligente de Generación de Rutas de Aprendizaje)** es una plataforma web de **evaluaciones diagnósticas adaptativas de Matemática al comienzo del año escolar** para cursos de **1.º a 8.º básico**, construida sobre el Currículum Nacional de Chile (MINEDUC).

- **Selección y corrección adaptativa:** motor determinista en Python con **22 OA oficiales**, **44 preguntas comprobables** (2 variantes por OA), control anti-ciclos y salida explícita `evidencia_insuficiente`.
- **Apoyo pedagógico posterior (RAG + Gemini):** genera explicaciones con fuentes del corpus sobre el punto de partida sugerido, sin intervenir en la decisión diagnóstica.
- **Privacidad y honestidad:** no almacena datos personales, no emite calificaciones oficiales y marca las relaciones de 7.º y 8.º básico como `pendiente_revision_docente`.

---

## 1. Requisitos previos
- **Python 3.12+** (verificado localmente en Python 3.14.8; contenedores en `python:3.12-slim`).
- **Git** y **Docker Desktop** (Compose v2).
- **`GEMINI_API_KEY`:** opcional; requerida **solo** si se activa `SIGRA_MODO=real` para las explicaciones RAG posteriores. El diagnóstico adaptativo completo funciona 100 % sin red.

---

## 2. Instalación limpia y configuración

### Windows 11 (PowerShell)
```powershell
git clone <URL_DEL_REPOSITORIO_SIGRA_2.0>
cd SIGRA_2.0
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

### Git Bash
```bash
git clone <URL_DEL_REPOSITORIO_SIGRA_2.0>
cd SIGRA_2.0
py -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt
cp .env.example .env
```

> Para activar el apoyo RAG en modo real fuera de Docker, instala `python -m pip install -r requirements.txt` y define `SIGRA_MODO=real` + `GEMINI_API_KEY` en `.env` (nunca subido a Git).

> **Panel Docente:** el acceso requiere la variable de entorno `SIGRA_CLAVE_DOCENTE` (sin ella el panel queda bloqueado). Con Docker Compose se toma de `.env`; en local sin Docker defínela en la terminal de la interfaz antes de arrancarla, por ejemplo `PowerShell: $env:SIGRA_CLAVE_DOCENTE = "tu-clave"`. Es un control de nivel prototipo (ver `docs/decisiones_y_limites.md`).

---

## 3. Arranque

### Con Docker Compose (recomendado para Gate 3)
```powershell
docker compose up --build -d
```
- **Interfaz de diagnóstico:** http://127.0.0.1:8080
- **API FastAPI / Swagger:** http://127.0.0.1:8000/docs
- **Salud API:** http://127.0.0.1:8000/salud

### En local sin Docker (dos terminales)
```powershell
# Terminal 1 (API)
.\.venv\Scripts\python.exe -m uvicorn sigra.api:app --host 127.0.0.1 --port 8000

# Terminal 2 (Interfaz)
.\.venv\Scripts\python.exe -m uvicorn interfaz.main:app --host 127.0.0.1 --port 8080
```

---

## 4. Pruebas y verificación
```powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe scripts/verificar_sigra.py
.\.venv\Scripts\python.exe scripts/verificar_sigra.py --con-docker
.\.venv\Scripts\python.exe scripts/registrar_ejecucion.py
.\.venv\Scripts\python.exe scripts/ensayo_demo.py
```

## 5. Detención
```powershell
docker compose down
```

## 6. Estructura del proyecto
```text
SIGRA_2.0/
├── sigra/
│   ├── mapa_curricular.py     # 22 OA oficiales (1.º-8.º), prerrequisitos justificados y verificación anti-ciclo
│   ├── banco_preguntas.py     # 44 preguntas comprobables (variantes A y B por OA) y normalizador
│   ├── motor_adaptativo.py    # Reglas adaptativas, evidencia_insuficiente e informe diagnóstico
│   ├── api.py / esquemas.py   # FastAPI + Pydantic v2 (/diagnosticos/*, /mapa-curricular, /salud)
│   ├── motor.py / rag.py      # Apoyo pedagógico posterior con Chroma + Gemini (o simulado rotulado)
│   └── seguridad.py / trazas.py
├── interfaz/                  # UI HTML de diagnóstico adaptativo + proxy FastAPI + Dockerfile
├── data/corpus/               # 6 documentos matemáticos de apoyo para explicaciones RAG
├── tests/                     # 47 pruebas (diagnóstico 1.º-8.º, contratos, escenarios B42 y seguridad B43)
├── scripts/                   # verificar_sigra.py, registrar_ejecucion.py, ensayo_demo.py
└── docs/                      # Ficha, mapa curricular, API, matrices, registro, decisiones, respaldo y defensa
```

## 7. Documentación de Gate 3
- [Ficha funcional](docs/ficha_funcional.md) | [Mapa curricular 1.º–8.º](docs/mapa_curricular.md)
- [Documentación API](docs/api.md) | [Decisiones y limitaciones](docs/decisiones_y_limites.md)
- [Matriz de pruebas (B42)](docs/matriz_pruebas.md) | [Matriz de riesgos (B43)](docs/matriz_riesgos.md)
- [Registro de ejecución (B41)](docs/registro_ejecucion.md) | [Respaldo de demo](docs/demo_respaldo.md)
- [Guion de defensa (8 min)](docs/guion_defensa.md) | [Presentación ejecutiva](docs/presentacion_ejecutiva.md)
