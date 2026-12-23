"""Módulo independiente de apoyos comunicativos y segmentación de instrucciones.

Presenta enunciados extensos o contextualizados por partes claras y fieles al
texto original, sin modificar el banco de preguntas, sin simplificar el objetivo
matemático y sin revelar procedimientos ni respuestas.
"""

from __future__ import annotations

from copy import deepcopy
import re

from sigra.apoyo_auditivo import verbalizar_enunciado_matematico
from sigra.apoyo_segmentacion_lotes import SEGMENTACION_LOTES_EXTRA
from sigra.banco_preguntas import INDICE_PREGUNTAS, normalizar_respuesta

# Piloto curado manualmente de 24 preguntas reales con enunciados extensos o
# multipaso (4 por cada una de las 6 familias diagnósticas; 3 por curso 1.º-8.º).
CATALOGO_SEGMENTACION: dict[str, dict] = {
    # =========================================================================
    # 1. Sentido Numérico y Operaciones (4: 1.º, 2.º, 5.º, 6.º)
    # =========================================================================
    "P-MA01-02-A": {
        "pregunta_id": "P-MA01-02-A",
        "fundamentacion": (
            "Separa el orden de la fila desde la puerta, la pregunta por el lugar "
            "de Sofía y la indicación de formato ordinal."
        ),
        "segmentos": [
            {"etiqueta": "Contexto y orden", "texto": "En una fila para entrar a la sala están en orden desde la puerta: Ana, Luis, Sofía, Pedro y Tomás."},
            {"etiqueta": "Pregunta", "texto": "¿Qué lugar ocupa Sofía?"},
            {"etiqueta": "Formato", "texto": "(Escribe el número ordinal, por ejemplo: 1º, 2º, 3º...)"},
        ],
    },
    "P-MA02-04-B": {
        "pregunta_id": "P-MA02-04-B",
        "fundamentacion": (
            "Separa la equivalencia de referencia (10 fichas = 1 lápiz), el largo "
            "de la mesa en lápices y la pregunta de estimación."
        ),
        "segmentos": [
            {"etiqueta": "Referencia", "texto": "Una fila de 10 fichas mide lo mismo que un lápiz."},
            {"etiqueta": "Dato de la mesa", "texto": "Si una mesa mide aproximadamente 6 lápices de largo,"},
            {"etiqueta": "Pregunta", "texto": "¿cuántas fichas cabrán a lo largo de la mesa: 16, 60 o 100?"},
        ],
    },
    "P-MA05-06-A": {
        "pregunta_id": "P-MA05-06-A",
        "fundamentacion": (
            "Separa el dinero disponible, los datos de la compra y la pregunta "
            "por el dinero sobrante."
        ),
        "segmentos": [
            {"etiqueta": "Dinero disponible", "texto": "Un curso juntó $18 000"},
            {"etiqueta": "Compra", "texto": "para comprar 12 pelotas que cuestan $1 200 cada una."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto dinero les sobra después de la compra? (Escribe solo el número)"},
        ],
    },
    "P-MA06-02-A": {
        "pregunta_id": "P-MA06-02-A",
        "fundamentacion": (
            "Separa el precio total de la bicicleta, las condiciones de pago "
            "(pie y cuotas) y la pregunta final."
        ),
        "segmentos": [
            {"etiqueta": "Precio total", "texto": "Una bicicleta cuesta $120 000."},
            {"etiqueta": "Forma de pago", "texto": "Si se da un pie de $30 000 y el resto se paga en 6 cuotas iguales,"},
            {"etiqueta": "Pregunta", "texto": "¿cuál es el valor de cada cuota? (Escribe solo el número)"},
        ],
    },
    # =========================================================================
    # 2. Racionales, Proporcionalidad y Potencias (4: 5.º, 6.º, 7.º, 8.º)
    # =========================================================================
    "P-MA05-13-A": {
        "pregunta_id": "P-MA05-13-A",
        "fundamentacion": (
            "Separa la cantidad bebida en la mañana, la bebida en la tarde, la "
            "pregunta total y la indicación de formato."
        ),
        "segmentos": [
            {"etiqueta": "Dato 1", "texto": "Matías bebió 1/2 litro de agua en la mañana"},
            {"etiqueta": "Dato 2", "texto": "y 1/6 de litro en la tarde."},
            {"etiqueta": "Pregunta y formato", "texto": "¿Qué fracción de litro bebió en total? (escribe como a/b simplificada o sin simplificar)"},
        ],
    },
    "P-MA06-08-B": {
        "pregunta_id": "P-MA06-08-B",
        "fundamentacion": (
            "Separa la distancia total de la meta, los dos tramos avanzados y la "
            "pregunta por lo que falta."
        ),
        "segmentos": [
            {"etiqueta": "Meta", "texto": "Un ciclista debe recorrer 10 km."},
            {"etiqueta": "Tramos recorridos", "texto": "En el primer tramo avanzó 3,45 km y en el segundo 4,125 km."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos kilómetros le faltan para llegar a la meta?"},
        ],
    },
    "P-MA07-03-A": {
        "pregunta_id": "P-MA07-03-A",
        "fundamentacion": (
            "Separa la fracción del terreno con verduras, la fracción de esa parte "
            "con lechugas y la pregunta sobre el terreno total."
        ),
        "segmentos": [
            {"etiqueta": "Primera parte", "texto": "En un huerto, 4/5 del terreno tiene verduras"},
            {"etiqueta": "Segunda parte", "texto": "y 2/3 de esa parte corresponde a lechugas."},
            {"etiqueta": "Pregunta", "texto": "¿Qué fracción del terreno total tiene lechugas? (escribe como a/b):"},
        ],
    },
    "P-MA08-02-B": {
        "pregunta_id": "P-MA08-02-B",
        "fundamentacion": (
            "Separa el contexto con los dos datos numéricos, la pregunta por la "
            "variación por hora y la indicación de formato con signo."
        ),
        "segmentos": [
            {"etiqueta": "Contexto y datos", "texto": "La temperatura de una cámara de frío varió -4,5 °C de manera constante durante 1,5 horas."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál fue la variación de temperatura por hora?"},
            {"etiqueta": "Formato", "texto": "(escribe el resultado con signo, por ejemplo: -2)"},
        ],
    },
    # =========================================================================
    # 3. Patrones, Álgebra y Funciones (4: 1.º, 3.º, 6.º, 8.º)
    # =========================================================================
    "P-MA01-12-A": {
        "pregunta_id": "P-MA01-12-A",
        "fundamentacion": (
            "Separa la cantidad en el platillo izquierdo, la cantidad en el "
            "platillo derecho y la pregunta de equilibrio."
        ),
        "segmentos": [
            {"etiqueta": "Platillo izquierdo", "texto": "En el platillo izquierdo de una balanza hay 9 cubos"},
            {"etiqueta": "Platillo derecho", "texto": "y en el platillo derecho hay 6 cubos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos cubos debes agregar al platillo derecho para que la balanza quede en equilibrio?"},
        ],
    },
    "P-MA03-12-A": {
        "pregunta_id": "P-MA03-12-A",
        "fundamentacion": (
            "Separa la descripción espacial en la tabla del 100, la secuencia "
            "numérica y la pregunta final."
        ),
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En una tabla del 100, un patrón avanza en diagonal bajando una fila y moviéndose un lugar a la derecha:"},
            {"etiqueta": "Secuencia", "texto": "12, 23, 34, 45, ___."},
            {"etiqueta": "Pregunta", "texto": "¿Qué número sigue?"},
        ],
    },
    "P-MA06-09-A": {
        "pregunta_id": "P-MA06-09-A",
        "fundamentacion": (
            "Separa los pares de la tabla, la regla dada y la pregunta por la "
            "figura 10."
        ),
        "segmentos": [
            {"etiqueta": "Datos de la tabla", "texto": "En una tabla que relaciona el número de figura (n) con la cantidad de cuadrados (c) se tiene: (1 → 5), (2 → 8), (3 → 11), (4 → 14)."},
            {"etiqueta": "Regla", "texto": "La regla es 3n + 2."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos cuadrados tendrá la figura 10?"},
        ],
    },
    "P-MA08-10-A": {
        "pregunta_id": "P-MA08-10-A",
        "fundamentacion": (
            "Separa el cobro del servicio de taxi, el modelo algebraico y la "
            "pregunta para 6 kilómetros."
        ),
        "segmentos": [
            {"etiqueta": "Tarifa", "texto": "Un servicio de taxi cobra $500 de bajada de bandera más $300 por cada kilómetro recorrido,"},
            {"etiqueta": "Modelo", "texto": "modelado por f(x) = 300x + 500."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto cuesta un viaje de 6 kilómetros? (escribe solo el número)"},
        ],
    },
    # =========================================================================
    # 4. Espacio, Formas y Transformaciones (4: 2.º, 3.º, 4.º, 8.º)
    # =========================================================================
    "P-MA02-14-A": {
        "pregunta_id": "P-MA02-14-A",
        "fundamentacion": (
            "Separa la escena de las tres casas, su orden de izquierda a derecha "
            "y la pregunta de ubicación relativa."
        ),
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un dibujo de una calle hay tres casas en fila de izquierda a derecha:"},
            {"etiqueta": "Orden", "texto": "primero la casa roja, al medio la casa azul y al final la casa verde."},
            {"etiqueta": "Pregunta", "texto": "¿De qué color es la casa que está a la izquierda de la casa azul?"},
        ],
    },
    "P-MA03-14-A": {
        "pregunta_id": "P-MA03-14-A",
        "fundamentacion": (
            "Separa la descripción de columnas y filas de la cuadrícula, la "
            "ubicación de la estrella y la pregunta con su formato."
        ),
        "segmentos": [
            {"etiqueta": "Cuadrícula", "texto": "En una cuadrícula con columnas A, B, C, D (de izquierda a derecha) y filas 1, 2, 3, 4 (de abajo hacia arriba),"},
            {"etiqueta": "Ubicación", "texto": "una estrella está ubicada en la columna B y en la fila 3."},
            {"etiqueta": "Pregunta", "texto": "¿Cómo se escribe la ubicación de la estrella usando letra y número? (por ejemplo, A1)"},
        ],
    },
    "P-MA04-15-A": {
        "pregunta_id": "P-MA04-15-A",
        "fundamentacion": (
            "Separa la estructura del mapa en cuadrícula, la posición de escuela "
            "y plaza, y la pregunta por la coordenada absoluta."
        ),
        "segmentos": [
            {"etiqueta": "Mapa", "texto": "En un mapa con cuadrícula (columnas A, B, C, D, E de izquierda a derecha; filas 1, 2, 3, 4, 5 de abajo hacia arriba),"},
            {"etiqueta": "Ubicaciones", "texto": "la escuela está en C3 y la plaza está 2 casillas al norte (arriba) de la escuela."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la coordenada absoluta de la plaza?"},
        ],
    },
    "P-MA08-14-A": {
        "pregunta_id": "P-MA08-14-A",
        "fundamentacion": (
            "Separa la primera transformación (traslación), la segunda "
            "transformación (reflexión) y la pregunta por las coordenadas finales."
        ),
        "segmentos": [
            {"etiqueta": "Primera transformación", "texto": "Al punto P(1, 2) primero se le aplica una traslación según el vector v = (3, 1),"},
            {"etiqueta": "Segunda transformación", "texto": "y al resultado se le aplica una reflexión respecto del eje X."},
            {"etiqueta": "Pregunta", "texto": "¿Cuáles son las coordenadas finales P''? (formato (x, y))"},
        ],
    },
    # =========================================================================
    # 5. Magnitudes y Geometría Métrica (4: 1.º, 4.º, 5.º, 7.º)
    # =========================================================================
    "P-MA01-16-A": {
        "pregunta_id": "P-MA01-16-A",
        "fundamentacion": (
            "Separa la forma de medir el tiempo, los aplausos de cada actividad "
            "y la pregunta de comparación."
        ),
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Sofía aplaude siempre al mismo ritmo para medir el tiempo."},
            {"etiqueta": "Datos", "texto": "Lavarse las manos le tomó 12 aplausos y atarse un zapato le tomó 8 aplausos."},
            {"etiqueta": "Pregunta", "texto": "¿Qué actividad duró MÁS tiempo: lavarse las manos o atarse un zapato?"},
        ],
    },
    "P-MA04-19-A": {
        "pregunta_id": "P-MA04-19-A",
        "fundamentacion": (
            "Separa la característica visual del ángulo, las dos marcas del "
            "transportador y la pregunta por la medida correcta."
        ),
        "segmentos": [
            {"etiqueta": "Observación", "texto": "Al medir un ángulo que es visiblemente MÁS CERRADO que un ángulo recto (90°),"},
            {"etiqueta": "Lectura en transportador", "texto": "el rayo apunta a la marca donde aparecen los números 60 y 120 en el transportador."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la medida correcta del ángulo?"},
        ],
    },
    "P-MA05-21-A": {
        "pregunta_id": "P-MA05-21-A",
        "fundamentacion": (
            "Separa las dimensiones de cada rectángulo, el dato de igual perímetro "
            "y la pregunta por el área mayor."
        ),
        "segmentos": [
            {"etiqueta": "Rectángulo A", "texto": "Un rectángulo A mide 6 cm de largo y 2 cm de ancho."},
            {"etiqueta": "Rectángulo B", "texto": "Un rectángulo B mide 4 cm de largo y 4 cm de ancho. Ambos tienen perímetro de 16 cm."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál tiene MAYOR área: el rectángulo A, el B o tienen igual área?"},
        ],
    },
    "P-MA07-10-B": {
        "pregunta_id": "P-MA07-10-B",
        "fundamentacion": (
            "Separa la propiedad general de los polígonos convexos, la figura "
            "específica (hexágono regular) y la pregunta."
        ),
        "segmentos": [
            {"etiqueta": "Propiedad", "texto": "La suma de los ángulos exteriores de cualquier polígono convexo es 360°."},
            {"etiqueta": "Figura", "texto": "En un hexágono regular (6 lados y ángulos iguales),"},
            {"etiqueta": "Pregunta", "texto": "¿cuántos grados mide cada ángulo exterior?"},
        ],
    },
    # =========================================================================
    # 6. Datos, Estadística y Probabilidad (4: 2.º, 3.º, 4.º, 7.º)
    # =========================================================================
    "P-MA02-22-B": {
        "pregunta_id": "P-MA02-22-B",
        "fundamentacion": (
            "Separa la clave del pictograma, los dibujos de sábado y domingo, y "
            "la pregunta puntual por el domingo."
        ),
        "segmentos": [
            {"etiqueta": "Clave del pictograma", "texto": "En un pictograma de ventas de helados, cada helado dibujado representa 5 helados vendidos."},
            {"etiqueta": "Datos", "texto": "El sábado hay 3 dibujos y el domingo hay 5 dibujos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos helados se vendieron el domingo?"},
        ],
    },
    "P-MA03-25-A": {
        "pregunta_id": "P-MA03-25-A",
        "fundamentacion": (
            "Separa la escala del eje vertical, las alturas de ambas barras y "
            "la pregunta por la diferencia."
        ),
        "segmentos": [
            {"etiqueta": "Escala del gráfico", "texto": "En un gráfico de barras sobre libros prestados, la escala del eje vertical va de 5 en 5."},
            {"etiqueta": "Datos de las barras", "texto": "La barra de Cuentos sube 6 marcas desde el 0 y la barra de Cómics sube 4 marcas."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos libros más de Cuentos que de Cómics se prestaron?"},
        ],
    },
    "P-MA04-25-A": {
        "pregunta_id": "P-MA04-25-A",
        "fundamentacion": (
            "Separa los resultados de la encuesta de 4.º básico, los resultados "
            "de la muestra del colegio y la pregunta comparativa."
        ),
        "segmentos": [
            {"etiqueta": "Encuesta 4.º básico", "texto": "En una encuesta a 40 estudiantes de 4.º básico, 26 prefieren Fútbol y el resto prefiere Básquetbol."},
            {"etiqueta": "Muestra del colegio", "texto": "En una muestra aleatoria de 40 estudiantes del colegio, 19 prefieren Fútbol y 21 Básquetbol."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos estudiantes más prefieren Básquetbol en la muestra del colegio que en 4.º básico?"},
        ],
    },
    "P-MA07-16-A": {
        "pregunta_id": "P-MA07-16-A",
        "fundamentacion": (
            "Separa el tamaño de la muestra, las frecuencias por hora de estudio "
            "y la pregunta por la frecuencia relativa porcentual."
        ),
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Una tabla de frecuencias registra las horas de estudio diario de una muestra de 20 estudiantes:"},
            {"etiqueta": "Frecuencias", "texto": "1 hora (frecuencia 4), 2 horas (frecuencia 8), 3 horas (frecuencia 6) y 4 horas (frecuencia 2)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la frecuencia relativa porcentual de quienes estudian 2 horas?"},
        ],
    },
    # =========================================================================
    # SUBLOTE 2.2.2 (24 preguntas reales extensas — 4 por familia)
    # =========================================================================
    "P-MA01-05-A": {
        "pregunta_id": "P-MA01-05-A",
        "fundamentacion": "Separa el referente del vaso pequeño, la relación del vaso grande y la pregunta con opciones.",
        "segmentos": [
            {"etiqueta": "Vaso pequeño", "texto": "En un vaso pequeño caben 5 bolitas."},
            {"etiqueta": "Vaso grande", "texto": "En otro vaso más grande cabe aproximadamente el doble de bolitas."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la mejor estimación para el vaso grande: 4, 10 o 20?"},
        ],
    },
    "P-MA05-06-B": {
        "pregunta_id": "P-MA05-06-B",
        "fundamentacion": "Separa la venta de poleras, el reparto entre socios y la pregunta final.",
        "segmentos": [
            {"etiqueta": "Venta", "texto": "Una tienda vendió 15 poleras a $4 000 cada una"},
            {"etiqueta": "Reparto", "texto": "y repartió la recaudación en partes iguales entre 3 socios."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto recibió cada socio? (Escribe solo el número)"},
        ],
    },
    "P-MA05-04-B": {
        "pregunta_id": "P-MA05-04-B",
        "fundamentacion": "Separa el total de estudiantes, la capacidad máxima por furgón y la condición de que viajen todos.",
        "segmentos": [
            {"etiqueta": "Datos del paseo", "texto": "En un paseo van 130 estudiantes"},
            {"etiqueta": "Capacidad", "texto": "en furgones con capacidad máxima de 8 estudiantes cada uno."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos furgones se necesitan como mínimo para que viajen TODOS?"},
        ],
    },
    "P-MA06-01-B": {
        "pregunta_id": "P-MA06-01-B",
        "fundamentacion": "Separa las frecuencias de ambos buses, la hora de salida conjunta y la pregunta.",
        "segmentos": [
            {"etiqueta": "Frecuencias", "texto": "Un bus sale cada 6 minutos y otro cada 8 minutos."},
            {"etiqueta": "Salida inicial", "texto": "Si salen juntos a las 8:00,"},
            {"etiqueta": "Pregunta", "texto": "¿en cuántos minutos más volverán a salir juntos por primera vez?"},
        ],
    },
    "P-MA04-11-A": {
        "pregunta_id": "P-MA04-11-A",
        "fundamentacion": "Separa los datos de la cuadrícula, la pregunta decimal y el ejemplo de formato.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "Una cuadrícula de 100 cuadrados iguales tiene 7 cuadrados pintados."},
            {"etiqueta": "Pregunta", "texto": "¿Qué número decimal representa la parte pintada?"},
            {"etiqueta": "Formato", "texto": "(usa coma, por ejemplo 0,25)"},
        ],
    },
    "P-MA07-02-A": {
        "pregunta_id": "P-MA07-02-A",
        "fundamentacion": "Separa la acción sobre el modelo de área, la pregunta sobre el rectángulo completo y el formato.",
        "segmentos": [
            {"etiqueta": "Situación", "texto": "En un modelo de área, se pinta la mitad de los 3/5 de un rectángulo."},
            {"etiqueta": "Pregunta", "texto": "¿Qué fracción del rectángulo completo quedó pintada?"},
            {"etiqueta": "Formato", "texto": "(escribe como a/b)"},
        ],
    },
    "P-MA07-03-B": {
        "pregunta_id": "P-MA07-03-B",
        "fundamentacion": "Separa el contenido de la botella, la capacidad de cada vaso y la pregunta.",
        "segmentos": [
            {"etiqueta": "Botella", "texto": "Una botella contiene 1,5 litros de agua"},
            {"etiqueta": "Vasos", "texto": "y se reparte en vasos de 0,25 litros cada uno."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos vasos completos se pueden llenar?"},
        ],
    },
    "P-MA08-05-B": {
        "pregunta_id": "P-MA08-05-B",
        "fundamentacion": "Separa el monto inicial, la tasa de interés anual y la pregunta al completar 1 año.",
        "segmentos": [
            {"etiqueta": "Capital inicial", "texto": "Una cuenta de ahorro parte con $50 000"},
            {"etiqueta": "Interés", "texto": "y entrega un interés anual del 10%."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto dinero habrá en la cuenta al completar 1 año?"},
        ],
    },
    "P-MA05-14-B": {
        "pregunta_id": "P-MA05-14-B",
        "fundamentacion": "Separa la regla verbal, los pares de ejemplo y la pregunta por la posición 8.",
        "segmentos": [
            {"etiqueta": "Regla", "texto": "En una sucesión, el término de cada posición se obtiene multiplicando la posición por 3 y sumando 1:"},
            {"etiqueta": "Ejemplos", "texto": "(1 → 4), (2 → 7), (3 → 10), (4 → 13)."},
            {"etiqueta": "Pregunta", "texto": "¿Qué número corresponde a la posición 8?"},
        ],
    },
    "P-MA08-07-B": {
        "pregunta_id": "P-MA08-07-B",
        "fundamentacion": "Separa el contexto de la máquina funcional, la tabla de valores y la pregunta inversa.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Una máquina funcional lineal transforma cada entrada x en y según la tabla:"},
            {"etiqueta": "Valores", "texto": "(1 → 5), (2 → 10), (3 → 15)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la entrada x si la salida es y = 35?"},
        ],
    },
    "P-MA06-09-B": {
        "pregunta_id": "P-MA06-09-B",
        "fundamentacion": "Separa el contexto de la tienda, la tabla de precios y la pregunta para 7 cuadernos.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Una tienda vende cuadernos según la tabla Cantidad (x) → Precio ($):"},
            {"etiqueta": "Datos", "texto": "(1 → 900), (2 → 1800), (3 → 2700), (4 → 3600)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto costarán 7 cuadernos?"},
        ],
    },
    "P-MA07-08-A": {
        "pregunta_id": "P-MA07-08-A",
        "fundamentacion": "Separa la condición de proporcionalidad directa con los datos conocidos y la pregunta para 5 horas.",
        "segmentos": [
            {"etiqueta": "Datos conocidos", "texto": "Un automóvil viaja a velocidad constante y recorre 180 km en 3 horas (proporcionalidad directa)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos kilómetros recorrerá en 5 horas?"},
        ],
    },
    "P-MA04-15-B": {
        "pregunta_id": "P-MA04-15-B",
        "fundamentacion": "Separa la descripción de la cuadrícula, las ubicaciones de hospital y biblioteca y la pregunta.",
        "segmentos": [
            {"etiqueta": "Mapa", "texto": "En un mapa con cuadrícula (columnas A, B, C, D, E de izquierda a derecha; filas 1, 2, 3, 4, 5 de abajo hacia arriba),"},
            {"etiqueta": "Ubicaciones", "texto": "el hospital está en B2 y la biblioteca está en D2."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas casillas hacia la derecha (este) debes avanzar desde el hospital para llegar a la biblioteca? (escribe solo el número)"},
        ],
    },
    "P-MA03-14-B": {
        "pregunta_id": "P-MA03-14-B",
        "fundamentacion": "Separa la estructura de la cuadrícula, el salto de la rana y la pregunta con formato.",
        "segmentos": [
            {"etiqueta": "Cuadrícula", "texto": "En una cuadrícula con columnas A, B, C, D (de izquierda a derecha) y filas 1, 2, 3, 4 (de abajo hacia arriba),"},
            {"etiqueta": "Movimiento", "texto": "una rana está en la casilla C2 y salta 1 casilla hacia arriba."},
            {"etiqueta": "Pregunta", "texto": "¿A qué casilla llega? (escribe letra y número, por ejemplo A1)"},
        ],
    },
    "P-MA05-16-A": {
        "pregunta_id": "P-MA05-16-A",
        "fundamentacion": "Separa el recorrido en X, el recorrido en Y y la pregunta por el par ordenado.",
        "segmentos": [
            {"etiqueta": "Recorrido en X", "texto": "En el primer cuadrante del plano cartesiano, un punto se ubica avanzando 5 unidades hacia la derecha por el eje X"},
            {"etiqueta": "Recorrido en Y", "texto": "y luego 2 unidades hacia arriba por el eje Y."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es su par ordenado? (escríbelo en formato (x, y))"},
        ],
    },
    "P-MA04-18-A": {
        "pregunta_id": "P-MA04-18-A",
        "fundamentacion": "Separa la posición inicial del vértice, la traslación aplicada y la pregunta por la columna final.",
        "segmentos": [
            {"etiqueta": "Posición inicial", "texto": "Un triángulo está en una cuadrícula y uno de sus vértices está en la columna 2, fila 3."},
            {"etiqueta": "Traslación", "texto": "Si trasladamos todo el triángulo 4 unidades hacia la derecha,"},
            {"etiqueta": "Pregunta", "texto": "¿en qué columna queda ese vértice? (escribe solo el número)"},
        ],
    },
    "P-MA01-16-B": {
        "pregunta_id": "P-MA01-16-B",
        "fundamentacion": "Separa los pasos de ambas actividades y la pregunta por la menor duración.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Para medir cuánto tarda cada actividad,"},
            {"etiqueta": "Datos", "texto": "Diego contó 5 pasos al mismo ritmo al cruzar la sala y 9 pasos al mismo ritmo al escribir su nombre."},
            {"etiqueta": "Pregunta", "texto": "¿Qué actividad duró MENOS tiempo: cruzar la sala o escribir su nombre?"},
        ],
    },
    "P-MA03-20-A": {
        "pregunta_id": "P-MA03-20-A",
        "fundamentacion": "Separa la posición del horario, la posición del minutero y la pregunta en formato digital.",
        "segmentos": [
            {"etiqueta": "Manecilla corta", "texto": "En un reloj análogo, la manecilla corta (horario) está un poco después del 4"},
            {"etiqueta": "Manecilla larga", "texto": "y la manecilla larga (minutero) apunta exactamente al número 3."},
            {"etiqueta": "Pregunta", "texto": "¿Qué hora marca el reloj en formato digital?"},
        ],
    },
    "P-MA06-20-B": {
        "pregunta_id": "P-MA06-20-B",
        "fundamentacion": "Separa la medida del ángulo a construir, la marca inicial en 20° y la pregunta.",
        "segmentos": [
            {"etiqueta": "Objetivo", "texto": "Para construir un ángulo de 115° con transportador,"},
            {"etiqueta": "Primer rayo", "texto": "el primer rayo se ubica en la marca de 20° (en vez de 0°)."},
            {"etiqueta": "Pregunta", "texto": "¿En qué marca de la misma escala debe ubicarse el segundo rayo?"},
        ],
    },
    "P-MA08-11-A": {
        "pregunta_id": "P-MA08-11-A",
        "fundamentacion": "Separa las medidas de la base triangular, la altura del prisma y la pregunta de volumen.",
        "segmentos": [
            {"etiqueta": "Base del prisma", "texto": "Un prisma recto tiene como base un triángulo rectángulo de base 8 cm y altura 5 cm."},
            {"etiqueta": "Altura del prisma", "texto": "Si la altura del prisma es 12 cm,"},
            {"etiqueta": "Pregunta", "texto": "¿cuál es su volumen en cm³?"},
        ],
    },
    "P-MA04-27-B": {
        "pregunta_id": "P-MA04-27-B",
        "fundamentacion": "Separa la escala del gráfico, las tres barras descritas y la pregunta por Gatos y Aves.",
        "segmentos": [
            {"etiqueta": "Escala", "texto": "En un gráfico de barras sobre mascotas atendidas en una veterinaria, el eje vertical va de 10 en 10."},
            {"etiqueta": "Barras", "texto": "La barra de Perros llega a 40, la barra de Gatos queda justo a la mitad entre 30 y 40, y la barra de Aves queda justo a la mitad entre 10 y 20."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas mascotas en total se atendieron entre Gatos y Aves?"},
        ],
    },
    "P-MA06-22-B": {
        "pregunta_id": "P-MA06-22-B",
        "fundamentacion": "Separa la clave del diagrama, los datos de cada grupo y la pregunta por la diferencia.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un diagrama de tallo y hojas de puntajes (clave 3 | 5 = 35):"},
            {"etiqueta": "Grupo 1", "texto": "Grupo 1 tiene tallo 2 con hojas 1, 2, 4 y tallo 3 con hojas 0, 2."},
            {"etiqueta": "Grupo 2", "texto": "Grupo 2 tiene tallo 3 con hojas 1, 4, 6 y tallo 4 con hojas 0, 2."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la diferencia entre el puntaje mayor del Grupo 2 y el puntaje menor del Grupo 1?"},
        ],
    },
    "P-MA08-16-A": {
        "pregunta_id": "P-MA08-16-A",
        "fundamentacion": "Separa los valores de ambas marcas, la alteración en el eje vertical y la pregunta con opciones.",
        "segmentos": [
            {"etiqueta": "Datos del gráfico", "texto": "Un gráfico de barras compara las ventas de dos marcas: Marca A = 98 y Marca B = 100,"},
            {"etiqueta": "Escala del eje", "texto": "pero el eje vertical comienza en 96 en vez de 0, haciendo que la barra B se vea el doble de alta que la A."},
            {"etiqueta": "Pregunta", "texto": "¿Qué tipo de manipulación presenta el gráfico? (Responde: eje truncado o datos falsos)"},
        ],
    },
    "P-MA03-24-B": {
        "pregunta_id": "P-MA03-24-B",
        "fundamentacion": "Separa la lista de puntajes, la pregunta por menor y mayor y el formato de respuesta.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "En un juego con dados se registraron los puntajes: 9, 3, 11, 5, 8."},
            {"etiqueta": "Pregunta", "texto": "Si ordenas los datos de menor a mayor, ¿cuál es el número que queda en el primer lugar (el menor) y cuál en el último (el mayor)?"},
            {"etiqueta": "Formato", "texto": "Responde escribiendo 'menor y mayor' (ejemplo: 1 y 9)."},
        ],
    },
    # =========================================================================
    # SUBLOTE 2.2.3 (24 preguntas reales extensas — 4 por familia)
    # =========================================================================
    "P-MA01-05-B": {
        "pregunta_id": "P-MA01-05-B",
        "fundamentacion": "Separa la cantidad de la primera bolsa, la comparación de la segunda bolsa y la pregunta de estimación.",
        "segmentos": [
            {"etiqueta": "Primera bolsa", "texto": "En una bolsa hay 10 dulces."},
            {"etiqueta": "Segunda bolsa", "texto": "En una segunda bolsa hay casi la misma cantidad, solo un poco menos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la mejor estimación para la segunda bolsa: 2, 8 o 16?"},
        ],
    },
    "P-MA04-07-B": {
        "pregunta_id": "P-MA04-07-B",
        "fundamentacion": "Separa la compra grupal con su costo, la condición de partes iguales y la pregunta.",
        "segmentos": [
            {"etiqueta": "Compra grupal", "texto": "Cuatro amigos compraron juntos un regalo que costó $1200"},
            {"etiqueta": "Reparto", "texto": "y lo pagaron en partes iguales."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto pagó cada amigo? (Escribe solo el número)"},
        ],
    },
    "P-MA03-07-B": {
        "pregunta_id": "P-MA03-07-B",
        "fundamentacion": "Separa los datos de ventas de mañana y tarde con el total, y la pregunta por la relación inversa.",
        "segmentos": [
            {"etiqueta": "Datos de venta", "texto": "Una tienda vendió 340 cuadernos en la mañana y 260 en la tarde, sumando 600 en total."},
            {"etiqueta": "Pregunta", "texto": "Usando la relación inversa, ¿cuánto es 600 - 260?"},
        ],
    },
    "P-MA04-07-A": {
        "pregunta_id": "P-MA04-07-A",
        "fundamentacion": "Separa la compra de cuadernos, el billete con que se paga y la pregunta por el vuelto.",
        "segmentos": [
            {"etiqueta": "Compra", "texto": "Sofía compró 3 cuadernos a $450 cada uno"},
            {"etiqueta": "Pago", "texto": "y pagó con un billete de $2000."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto dinero recibió de vuelto? (Escribe solo el número)"},
        ],
    },
    "P-MA06-05-B": {
        "pregunta_id": "P-MA06-05-B",
        "fundamentacion": "Separa la pregunta sobre ubicación en la recta numérica y el ejemplo de formato.",
        "segmentos": [
            {"etiqueta": "Pregunta", "texto": "¿Entre qué dos números naturales consecutivos se ubica la fracción 11/4 en la recta numérica?"},
            {"etiqueta": "Formato", "texto": "(escribe como a y b, ejemplo: 1 y 2)"},
        ],
    },
    "P-MA06-08-A": {
        "pregunta_id": "P-MA06-08-A",
        "fundamentacion": "Separa la cantidad requerida por la receta, lo ya agregado y la pregunta por lo que falta.",
        "segmentos": [
            {"etiqueta": "Receta", "texto": "Una receta necesita 2 1/2 tazas de harina"},
            {"etiqueta": "Ya agregado", "texto": "y ya se agregaron 1 3/4 tazas."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas tazas de harina faltan? (escribe como a/b)"},
        ],
    },
    "P-MA05-11-B": {
        "pregunta_id": "P-MA05-11-B",
        "fundamentacion": "Separa los tres tiempos registrados y la pregunta por el tiempo menor.",
        "segmentos": [
            {"etiqueta": "Tiempos registrados", "texto": "En una carrera, los tiempos en segundos fueron: Ana 12,085 s, Bruno 12,12 s y Carla 12,09 s."},
            {"etiqueta": "Pregunta", "texto": "¿Quién obtuvo el tiempo menor?"},
        ],
    },
    "P-MA06-07-B": {
        "pregunta_id": "P-MA06-07-B",
        "fundamentacion": "Separa el volumen del bidón, el reparto en 3 jarras y la pregunta.",
        "segmentos": [
            {"etiqueta": "Contenido", "texto": "Un bidón tiene 7,5 litros de agua"},
            {"etiqueta": "Reparto", "texto": "y se reparte en partes iguales en 3 jarras."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos litros recibe cada jarra?"},
        ],
    },
    "P-MA05-14-A": {
        "pregunta_id": "P-MA05-14-A",
        "fundamentacion": "Separa los pares conocidos de la sucesión de múltiplos y la pregunta por la posición 10.",
        "segmentos": [
            {"etiqueta": "Sucesión", "texto": "Observa la sucesión de múltiplos: posición 1 → 6, posición 2 → 12, posición 3 → 18, posición 4 → 24."},
            {"etiqueta": "Pregunta", "texto": "¿Qué número estará en la posición 10?"},
        ],
    },
    "P-MA06-10-B": {
        "pregunta_id": "P-MA06-10-B",
        "fundamentacion": "Separa la expresión general del perímetro, el valor dado para el lado y la pregunta.",
        "segmentos": [
            {"etiqueta": "Expresión general", "texto": "El perímetro de un cuadrado de lado a se generaliza con la expresión 4a."},
            {"etiqueta": "Valor y pregunta", "texto": "Si a = 7 cm, ¿cuál es el valor de 4a? (escribe solo el número)"},
        ],
    },
    "P-MA07-08-B": {
        "pregunta_id": "P-MA07-08-B",
        "fundamentacion": "Separa la situación de proporcionalidad inversa conocida y la pregunta para 8 trabajadores.",
        "segmentos": [
            {"etiqueta": "Datos conocidos", "texto": "Para pintar una sala, 4 trabajadores tardan 6 horas (proporcionalidad inversa)."},
            {"etiqueta": "Pregunta", "texto": "Al mismo ritmo, ¿cuántas horas tardarán 8 trabajadores?"},
        ],
    },
    "P-MA04-13-B": {
        "pregunta_id": "P-MA04-13-B",
        "fundamentacion": "Separa los pares conocidos de la tabla Entrada → Salida y la pregunta para 31.",
        "segmentos": [
            {"etiqueta": "Tabla", "texto": "En una tabla Entrada → Salida se cumple: (10 → 17), (15 → 22), (23 → 30), (31 → ___)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el número de salida para 31?"},
        ],
    },
    "P-MA04-18-B": {
        "pregunta_id": "P-MA04-18-B",
        "fundamentacion": "Separa la distancia del punto al eje vertical, la acción de reflexión y la pregunta.",
        "segmentos": [
            {"etiqueta": "Posición inicial", "texto": "Un punto P está a 3 cuadritos a la izquierda de un eje vertical de simetría."},
            {"etiqueta": "Reflexión", "texto": "Si reflejas el punto P respecto de ese eje,"},
            {"etiqueta": "Pregunta", "texto": "¿a cuántos cuadritos a la derecha del eje quedará su imagen? (escribe solo el número)"},
        ],
    },
    "P-MA06-14-B": {
        "pregunta_id": "P-MA06-14-B",
        "fundamentacion": "Separa la medida del ángulo interior del hexágono regular y la pregunta sobre el teselado.",
        "segmentos": [
            {"etiqueta": "Dato geométrico", "texto": "El ángulo interior de un hexágono regular mide 120°."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos hexágonos regulares se juntan en un vértice para formar un teselado como un panal de abejas? (escribe solo el número)"},
        ],
    },
    "P-MA05-17-B": {
        "pregunta_id": "P-MA05-17-B",
        "fundamentacion": "Separa el contexto del cubo, la propiedad de ambas caras y la pregunta de clasificación.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un cubo (como una habitación cúbica),"},
            {"etiqueta": "Propiedad", "texto": "la cara del techo y la cara del piso nunca se intersectan y siempre están a la misma distancia."},
            {"etiqueta": "Pregunta", "texto": "¿Son caras paralelas o perpendiculares?"},
        ],
    },
    "P-MA05-16-B": {
        "pregunta_id": "P-MA05-16-B",
        "fundamentacion": "Separa los tres vértices conocidos del rectángulo y la pregunta por el cuarto vértice D.",
        "segmentos": [
            {"etiqueta": "Vértices dados", "texto": "Los vértices de un rectángulo en el primer cuadrante son A(1, 1), B(5, 1), C(5, 4) y D."},
            {"etiqueta": "Pregunta", "texto": "¿Cuáles son las coordenadas del vértice D para cerrar el rectángulo? (formato (x, y))"},
        ],
    },
    "P-MA03-19-A": {
        "pregunta_id": "P-MA03-19-A",
        "fundamentacion": "Separa los dos hitos con sus años en la línea de tiempo y la pregunta por los años transcurridos.",
        "segmentos": [
            {"etiqueta": "Hitos", "texto": "En una línea de tiempo familiar, Lucas nació en 2016 y aprendió a andar en bicicleta en 2022."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos años pasaron entre su nacimiento y cuando aprendió a andar en bicicleta?"},
        ],
    },
    "P-MA01-18-A": {
        "pregunta_id": "P-MA01-18-A",
        "fundamentacion": "Separa la línea de partida, las dos comparaciones de largo y la pregunta por el lápiz más corto.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Tres lápices están ordenados desde la misma línea de partida:"},
            {"etiqueta": "Comparaciones", "texto": "el lápiz rojo llega más lejos que el azul, y el azul llega más lejos que el verde."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál lápiz es el MÁS CORTO?"},
        ],
    },
    "P-MA04-19-B": {
        "pregunta_id": "P-MA04-19-B",
        "fundamentacion": "Separa la lista de los tres ángulos medidos y la pregunta por la mayor abertura.",
        "segmentos": [
            {"etiqueta": "Ángulos construidos", "texto": "Camila construyó tres ángulos con transportador: el ángulo A mide 115°, el ángulo B mide 85° y el ángulo C mide 140°."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál de los tres ángulos tiene la MAYOR abertura?"},
        ],
    },
    "P-MA04-24-A": {
        "pregunta_id": "P-MA04-24-A",
        "fundamentacion": "Separa la cantidad de pisos, la composición de cada piso y la pregunta por el volumen.",
        "segmentos": [
            {"etiqueta": "Pisos", "texto": "Una caja se llenó exactamente con 2 pisos iguales de cubitos unitarios."},
            {"etiqueta": "Cada piso", "texto": "Cada piso tiene 3 filas de 4 cubitos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el volumen de la caja en unidades de cubo?"},
        ],
    },
    "P-MA06-22-A": {
        "pregunta_id": "P-MA06-22-A",
        "fundamentacion": "Separa los tiempos del Equipo A, los del Equipo B y la pregunta por el equipo más rápido.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un diagrama de puntos de tiempos (en segundos) de dos equipos:"},
            {"etiqueta": "Datos", "texto": "Equipo A tiene datos en 12, 13, 13, 14, 14 y Equipo B tiene datos en 15, 16, 16, 17, 18."},
            {"etiqueta": "Pregunta", "texto": "¿Qué equipo fue en general más rápido (menor tiempo)? Responde A o B."},
        ],
    },
    "P-MA03-26-A": {
        "pregunta_id": "P-MA03-26-A",
        "fundamentacion": "Separa el tema del diagrama de puntos, los conteos por valor y la pregunta por el total.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un diagrama de puntos sobre la cantidad de hermanos de un grupo de amigos,"},
            {"etiqueta": "Puntos", "texto": "sobre el 0 hay 2 puntos, sobre el 1 hay 5 puntos, sobre el 2 hay 3 puntos y sobre el 3 hay 1 punto."},
            {"etiqueta": "Pregunta", "texto": "¿A cuántos amigos se les preguntó en total?"},
        ],
    },
    "P-MA04-25-B": {
        "pregunta_id": "P-MA04-25-B",
        "fundamentacion": "Separa el contenido de la bolsa, el resultado del primer experimento y la pregunta sobre repetirlo.",
        "segmentos": [
            {"etiqueta": "Bolsa", "texto": "En una bolsa hay 10 fichas rojas y 10 azules."},
            {"etiqueta": "Primer experimento", "texto": "Se sacan al azar 10 fichas (con reposición) y salen 6 rojas y 4 azules."},
            {"etiqueta": "Pregunta", "texto": "Si se repite el experimento otra vez, ¿saldrán obligatoriamente 6 rojas y 4 azules? Responde Sí o No."},
        ],
    },
    "P-MA06-24-B": {
        "pregunta_id": "P-MA06-24-B",
        "fundamentacion": "Separa el tema del gráfico doble, los datos de Marzo y Abril, y la pregunta enfocada en 6.º B.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un gráfico de barra doble sobre libros leídos por 6.º A y 6.º B en dos meses:"},
            {"etiqueta": "Datos", "texto": "en Marzo 6.º A leyó 18 y 6.º B leyó 15; en Abril 6.º A leyó 14 y 6.º B leyó 22."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos libros leyó en total el 6.º B entre ambos meses?"},
        ],
    },
}

CATALOGO_SEGMENTACION.update(SEGMENTACION_LOTES_EXTRA)


def obtener_segmentacion_pregunta(pregunta_id: str) -> dict | None:
    """Devuelve la segmentación determinista con texto verbalizado por segmento, o None."""
    pid = (pregunta_id or "").strip()
    registro = CATALOGO_SEGMENTACION.get(pid)
    if registro is None:
        return None
    copia = deepcopy(registro)
    for seg in copia["segmentos"]:
        verb = verbalizar_enunciado_matematico(seg["texto"])
        seg["texto_verbalizado"] = verb["texto_verbalizado"] if verb["ok"] else ""
    return copia


def listar_segmentaciones_disponibles() -> dict[str, dict]:
    """Devuelve copia del catálogo completo de segmentaciones curadas."""
    return {pid: obtener_segmentacion_pregunta(pid) for pid in CATALOGO_SEGMENTACION}


def _extraer_numeros(texto: str) -> list[str]:
    """Extrae todos los tokens numéricos presentes en un texto para verificar integridad."""
    return re.findall(r"\d+(?:,\d+)?", texto)


def validar_catalogo_segmentacion() -> list[str]:
    """Verifica que las 24 segmentaciones conserven íntegramente el enunciado y sus datos."""
    errores: list[str] = []
    for pid, reg in CATALOGO_SEGMENTACION.items():
        preg = INDICE_PREGUNTAS.get(pid)
        if preg is None:
            errores.append(f"{pid}: no existe en BANCO_PREGUNTAS.")
            continue
        segs = reg.get("segmentos") or []
        if len(segs) < 2:
            errores.append(f"{pid}: debe tener al menos 2 segmentos.")
            continue

        # Verificar que al unir los segmentos se conserva exactamente el enunciado original.
        unido = re.sub(r"\s+", " ", " ".join(s["texto"].strip() for s in segs)).strip()
        original = re.sub(r"\s+", " ", preg["enunciado"].strip()).strip()
        if unido != original:
            errores.append(
                f"{pid}: los segmentos unidos no coinciden exactamente con el enunciado original."
            )

        # Verificar que se preservan exactamente todos los números del enunciado.
        if _extraer_numeros(unido) != _extraer_numeros(original):
            errores.append(f"{pid}: discrepancia de cantidades numéricas en la segmentación.")

        # Verificar que ninguna etiqueta filtre la respuesta esperada.
        resp_norm = normalizar_respuesta(preg["respuesta_modelo"])
        enunciado_norm = normalizar_respuesta(original)
        if resp_norm and resp_norm not in enunciado_norm:
            for s in segs:
                if resp_norm in normalizar_respuesta(s["etiqueta"]):
                    errores.append(f"{pid}: etiqueta '{s['etiqueta']}' podría filtrar respuesta.")

        # Verificar que cada segmento se verbaliza limpiamente.
        for idx, s in enumerate(segs, start=1):
            verb = verbalizar_enunciado_matematico(s["texto"])
            if not verb["ok"] or not verb["texto_verbalizado"]:
                errores.append(f"{pid}: segmento {idx} no verbaliza correctamente.")

    return errores
