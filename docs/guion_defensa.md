# Guion de Defensa Técnica (8 minutos) y Demo (2 minutos) — SIGRA 2.0

## Distribución del tiempo (total: 8 minutos)
| Bloque | Minuto | Contenido clave |
|---|---|---|
| **1. Problema y propósito real** | 0:00 – 1:15 | SIGRA (*Sistema Inteligente de Generación de Rutas de Aprendizaje*): diagnóstico adaptativo de inicio de año por curso (1.º–8.º básico) para detectar brechas y sugerir rutas diferenciadas. |
| **2. Mapa curricular y reglas adaptativas** | 1:15 – 2:45 | 182 OA oficiales MINEDUC (1.º–8.º básico) organizados en 6 Familias Diagnósticas y 18 Subcampos (1.º–6.º `fundamentado_bases_mineduc`; 7.º–8.º `pendiente_revision_docente`), 364 preguntas con variantes A/B, rutas de retroceso principal y alternativo, reglas anti-ciclo y salida `evidencia_insuficiente`. |
| **3. Demostración en vivo (~2 min)** | 2:45 – 4:45 | Recorrido real en 6.º básico sobre `http://127.0.0.1:8080` + explicación posterior RAG con fuentes (con [demo_respaldo.md](demo_respaldo.md) listo). |
| **4. Arquitectura, pruebas y seguridad** | 4:45 – 6:30 | Dos contenedores Docker (`interfaz` + `api`), 47 pruebas en `pytest`, separación entre motor determinista y RAG posterior, privacidad sin datos personales y límites honestos. |
| **5. Decisiones, límites y cierre** | 6:30 – 8:00 | Taxonomía propia SIGRA (6 Familias Diagnósticas y 18 Subcampos), validación docente pendiente para 7.º–8.º, transferencia pendiente y cierre. |

## Guion paso a paso de la demostración en vivo (~2 minutos)
1. **Estado y mapa curricular (20 s):** abrir `http://127.0.0.1:8080`, mostrar los 8 cursos habilitados (`1.º`–`8.º`), seleccionar `6.º básico` y mostrar la vista previa de los OA de entrada (`MA05 OA 09`, `MA05 OA 08`).
2. **Error aislado vs error reiterado (35 s):** iniciar diagnóstico en `6.º básico`; responder mal la variante A de `MA05 OA 09` y mostrar que **no baja aún**, sino que presenta variante B. Al fallar variante B (0/2), el motor desciende al prerrequisito validado `MA05 OA 07`.
3. **Cierre y ruta recorrida (35 s):** completar las preguntas hasta obtener el **Informe Diagnóstico**, destacando: ruta recorrida, tabla de evidencias, aprendizajes con apoyo, **punto de partida sugerido (`MA04 OA 09`)** y aviso de que no es calificación oficial.
4. **Explicación posterior RAG (15 s):** pulsar *"Ver explicación pedagógica de apoyo (RAG con fuentes)"* y mostrar que la IA explica el punto de partida citando el corpus sin alterar el nivel calculado.
5. **Verificación técnica (15 s):** mostrar `python scripts/verificar_sigra.py` con 47/47 pruebas aprobadas y sin secretos.
