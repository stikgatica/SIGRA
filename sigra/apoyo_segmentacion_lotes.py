"""Ampliación curada de segmentación de instrucciones (Sublotes 2.2.4 a 2.2.7).

Cubre los 96 enunciados extensos y contextualizados restantes del banco SIGRA
(llevando el total a 168 segmentaciones curadas, mientras los enunciados breves
y unitarios permanecen sin segmentación artificial).
"""

from __future__ import annotations

SEGMENTACION_LOTES_EXTRA: dict[str, dict] = {
    # =========================================================================
    # SUBLOTE 2.2.4 (24 preguntas extensas: 1 a 24)
    # =========================================================================
    "P-MA03-26-B": {
        "pregunta_id": "P-MA03-26-B",
        "fundamentacion": "Separa los datos del diagrama de puntos de la pregunta con condición '2 o más'.",
        "segmentos": [
            {"etiqueta": "Diagrama y datos", "texto": "En un diagrama de puntos sobre la cantidad de hermanos de un grupo de amigos (sobre el 0 hay 2 puntos, sobre el 1 hay 5 puntos, sobre el 2 hay 3 puntos y sobre el 3 hay 1 punto),"},
            {"etiqueta": "Pregunta", "texto": "¿cuántos amigos tienen 2 o más hermanos?"},
        ],
    },
    "P-MA07-17-B": {
        "pregunta_id": "P-MA07-17-B",
        "fundamentacion": "Separa las edades del taller con media y mediana de la pregunta comparativa.",
        "segmentos": [
            {"etiqueta": "Datos y medidas", "texto": "En un taller las edades de 5 participantes son 12, 13, 13, 14 y 48 años, por lo que la media es 20 y la mediana es 13."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál de estas dos medidas representa mejor la edad típica del grupo: media o mediana?"},
        ],
    },
    "P-MA04-27-A": {
        "pregunta_id": "P-MA04-27-A",
        "fundamentacion": "Separa la clave del pictograma, los datos de viernes y sábado, y la pregunta por la diferencia.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un pictograma de entradas vendidas al cine, cada boleto dibujado representa 20 entradas."},
            {"etiqueta": "Datos", "texto": "El viernes hay 5 boletos y el sábado hay 8 boletos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas entradas más se vendieron el sábado que el viernes?"},
        ],
    },
    "P-MA04-17-A": {
        "pregunta_id": "P-MA04-17-A",
        "fundamentacion": "Separa la condición de simetría vertical y la pregunta entre las letras A y F.",
        "segmentos": [
            {"etiqueta": "Condición", "texto": "Al doblar una letra mayúscula por una línea vertical justo al medio para que ambas mitades coincidan exactamente,"},
            {"etiqueta": "Pregunta", "texto": "¿cuál de estas dos letras tiene línea de simetría vertical: la letra A o la letra F?"},
        ],
    },
    "P-MA01-20-B": {
        "pregunta_id": "P-MA01-20-B",
        "fundamentacion": "Separa la clave del pictograma, los conteos por deporte y la pregunta por el menor.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un pictograma de deportes favoritos (cada pelota representa 1 estudiante),"},
            {"etiqueta": "Datos", "texto": "Fútbol tiene 8 pelotas, Natación tiene 5 pelotas y Tenis tiene 2 pelotas."},
            {"etiqueta": "Pregunta", "texto": "¿Qué deporte tuvo menos preferencias?"},
        ],
    },
    "P-MA05-26-A": {
        "pregunta_id": "P-MA05-26-A",
        "fundamentacion": "Separa las cuatro temperaturas registradas y la pregunta por el aumento entre Martes y Miércoles.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "Un gráfico de línea muestra la temperatura durante 4 días:"},
            {"etiqueta": "Temperaturas", "texto": "Lunes 14 °C, Martes 16 °C, Miércoles 22 °C y Jueves 20 °C."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos grados aumentó la temperatura entre el Martes y el Miércoles?"},
        ],
    },
    "P-MA07-19-B": {
        "pregunta_id": "P-MA07-19-B",
        "fundamentacion": "Separa el experimento de dos monedas, la pregunta de probabilidad y el formato irreducible.",
        "segmentos": [
            {"etiqueta": "Experimento", "texto": "Si lanzas dos monedas equilibradas a la vez (usando un diagrama de árbol),"},
            {"etiqueta": "Pregunta", "texto": "¿cuál es la probabilidad teórica de obtener exactamente una Cara y un Sello?"},
            {"etiqueta": "Formato", "texto": "Responde como fracción irreducible."},
        ],
    },
    "P-MA05-27-A": {
        "pregunta_id": "P-MA05-27-A",
        "fundamentacion": "Separa la clave, los tres tallos con sus hojas y la pregunta por la cantidad total de datos.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un diagrama de tallo y hojas de edades (clave: 2 | 3 = 23):"},
            {"etiqueta": "Tallos y hojas", "texto": "Tallo 1 tiene hojas 4, 7; Tallo 2 tiene hojas 0, 3, 5; Tallo 3 tiene hoja 1."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos datos hay en total en este diagrama?"},
        ],
    },
    "P-MA07-15-B": {
        "pregunta_id": "P-MA07-15-B",
        "fundamentacion": "Separa el resultado de la muestra (4 %) y la pregunta de estimación sobre 1 000 ampolletas.",
        "segmentos": [
            {"etiqueta": "Muestra", "texto": "En una fábrica de 1 000 ampolletas se revisó una muestra aleatoria de 25 ampolletas y 1 salió defectuosa (4%)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas ampolletas defectuosas se estima que habrá en total en las 1 000?"},
        ],
    },
    "P-MA06-14-A": {
        "pregunta_id": "P-MA06-14-A",
        "fundamentacion": "Separa el contexto del teselado de cuadrados y la pregunta sobre el vértice de 360°.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un teselado regular formado únicamente por cuadrados,"},
            {"etiqueta": "Pregunta", "texto": "¿cuántos cuadrados se juntan exactamente en un mismo vértice para completar 360° sin dejar huecos? (escribe solo el número)"},
        ],
    },
    "P-MA05-26-B": {
        "pregunta_id": "P-MA05-26-B",
        "fundamentacion": "Separa el total semanal, las ventas de lunes y martes y la pregunta por el miércoles.",
        "segmentos": [
            {"etiqueta": "Total", "texto": "En una tabla de ventas semanales el total de lunes a miércoles fue 120 cuadernos."},
            {"etiqueta": "Datos conocidos", "texto": "El lunes se vendieron 35 y el martes 45."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos cuadernos faltan por anotar para el miércoles?"},
        ],
    },
    "P-MA05-27-B": {
        "pregunta_id": "P-MA05-27-B",
        "fundamentacion": "Separa la clave del diagrama, los tallos y hojas y la pregunta por el dato mayor.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un diagrama de tallo y hojas de edades (clave: 2 | 3 = 23):"},
            {"etiqueta": "Tallos y hojas", "texto": "Tallo 1 tiene hojas 4, 7; Tallo 2 tiene hojas 0, 3, 5; Tallo 3 tiene hoja 1."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el dato mayor del conjunto?"},
        ],
    },
    "P-MA08-14-B": {
        "pregunta_id": "P-MA08-14-B",
        "fundamentacion": "Separa la primera reflexión en eje X, la segunda en eje Y y la pregunta por Q''.",
        "segmentos": [
            {"etiqueta": "Primera reflexión", "texto": "Si al punto Q(3, 5) se le aplica primero una reflexión respecto del eje X"},
            {"etiqueta": "Segunda reflexión", "texto": "y luego una reflexión respecto del eje Y,"},
            {"etiqueta": "Pregunta", "texto": "¿cuáles son las coordenadas finales Q''? (formato (x, y))"},
        ],
    },
    "P-MA08-16-B": {
        "pregunta_id": "P-MA08-16-B",
        "fundamentacion": "Separa el propósito comunicativo de los datos temporales y la pregunta de selección de gráfico.",
        "segmentos": [
            {"etiqueta": "Propósito", "texto": "Si quieres mostrar cómo cambió la temperatura promedio mensual de una ciudad desde Enero hasta Diciembre,"},
            {"etiqueta": "Pregunta", "texto": "¿qué gráfico es más apropiado: gráfico de línea o gráfico circular?"},
        ],
    },
    "P-MA02-14-B": {
        "pregunta_id": "P-MA02-14-B",
        "fundamentacion": "Separa el contexto de la repisa, los cuatro objetos en orden y la pregunta de ubicación relativa.",
        "segmentos": [
            {"etiqueta": "Orden en fila", "texto": "En un dibujo de una repisa hay cuatro objetos ordenados en fila de izquierda a derecha: taza, plato, vaso y cuchara."},
            {"etiqueta": "Pregunta", "texto": "¿Qué objeto está inmediatamente a la derecha del plato?"},
        ],
    },
    "P-MA02-21-A": {
        "pregunta_id": "P-MA02-21-A",
        "fundamentacion": "Separa el contexto de lanzamientos, las alturas de las tres barras y la pregunta.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un gráfico de barras sobre 15 lanzamientos de un dado,"},
            {"etiqueta": "Barras", "texto": "la barra del 3 llega hasta 5, la del 4 llega hasta 6 y la del 5 llega hasta 4."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál resultado apareció más veces?"},
        ],
    },
    "P-MA01-13-B": {
        "pregunta_id": "P-MA01-13-B",
        "fundamentacion": "Separa la distribución en las tres repisas y la pregunta por el objeto debajo de los lápices.",
        "segmentos": [
            {"etiqueta": "Ubicación en repisas", "texto": "En un estante de tres repisas, los libros están en la repisa de arriba, los lápices en la del medio y las mochilas en la de abajo."},
            {"etiqueta": "Pregunta", "texto": "¿Qué objeto está debajo de los lápices?"},
        ],
    },
    "P-MA08-17-B": {
        "pregunta_id": "P-MA08-17-B",
        "fundamentacion": "Separa los dos experimentos independientes, la pregunta de probabilidad y el formato.",
        "segmentos": [
            {"etiqueta": "Experimento", "texto": "Se lanza una moneda equilibrada (2 resultados) y un dado común (6 resultados)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la probabilidad de obtener Cara y el número 5?"},
            {"etiqueta": "Formato", "texto": "Responde como fracción irreducible."},
        ],
    },
    "P-MA03-25-B": {
        "pregunta_id": "P-MA03-25-B",
        "fundamentacion": "Separa la clave del pictograma, los símbolos del 3.º A y la pregunta.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un pictograma de botellas recicladas, cada botella dibujada representa 10 botellas."},
            {"etiqueta": "Datos", "texto": "Si el 3.º A tiene 3 botellas completas y media botella,"},
            {"etiqueta": "Pregunta", "texto": "¿cuántas botellas recicló?"},
        ],
    },
    "P-MA06-13-B": {
        "pregunta_id": "P-MA06-13-B",
        "fundamentacion": "Separa las dimensiones del paralelepípedo y la pregunta por el área total.",
        "segmentos": [
            {"etiqueta": "Dimensiones", "texto": "Un paralelepípedo recto (caja rectangular) mide 5 cm de largo, 3 cm de ancho y 2 cm de alto."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el área total de su superficie en cm²? (escribe solo el número):"},
        ],
    },
    "P-MA06-20-A": {
        "pregunta_id": "P-MA06-20-A",
        "fundamentacion": "Separa las dos marcas leídas en el transportador y la pregunta por la medida del ángulo.",
        "segmentos": [
            {"etiqueta": "Lecturas", "texto": "Al medir un ángulo con un transportador, un rayo apunta a la marca de 25° y el otro rayo apunta a la marca de 105° en la misma escala."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos grados mide el ángulo?"},
        ],
    },
    "P-MA02-16-A": {
        "pregunta_id": "P-MA02-16-A",
        "fundamentacion": "Separa los atributos de la figura 3D con su referente cotidiano y la pregunta.",
        "segmentos": [
            {"etiqueta": "Atributos", "texto": "Soy una figura 3D que tiene 1 cara plana con forma de círculo, una superficie curva que rueda y una punta (cúspide), como un gorro de cumpleaños."},
            {"etiqueta": "Pregunta", "texto": "¿Qué figura 3D soy?"},
        ],
    },
    "P-MA05-25-B": {
        "pregunta_id": "P-MA05-25-B",
        "fundamentacion": "Separa el contenido de Bolsa A, Bolsa B y la pregunta sobre mayor posibilidad de sacar roja.",
        "segmentos": [
            {"etiqueta": "Bolsa A", "texto": "La Bolsa A tiene 2 fichas rojas y 2 azules."},
            {"etiqueta": "Bolsa B", "texto": "La Bolsa B tiene 3 fichas rojas y 7 azules."},
            {"etiqueta": "Pregunta", "texto": "Si quieres sacar una ficha roja sin mirar, ¿qué bolsa conviene elegir: A o B?"},
        ],
    },
    "P-MA03-23-B": {
        "pregunta_id": "P-MA03-23-B",
        "fundamentacion": "Separa el total de encuestados con los talleres conocidos y la pregunta por Deportes.",
        "segmentos": [
            {"etiqueta": "Datos de la encuesta", "texto": "Se encuestó a 30 estudiantes sobre su taller favorito: 12 eligieron Arte, 10 eligieron Música y el resto eligió Deportes."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos estudiantes eligieron Deportes?"},
        ],
    },
    # =========================================================================
    # SUBLOTE 2.2.5 (24 preguntas extensas: 25 a 48)
    # =========================================================================
    "P-MA07-14-A": {
        "pregunta_id": "P-MA07-14-A",
        "fundamentacion": "Separa la posición inicial del punto A, el vector aplicado y la pregunta con formato.",
        "segmentos": [
            {"etiqueta": "Punto inicial", "texto": "Un punto A está en (-2, 3) en el plano cartesiano."},
            {"etiqueta": "Desplazamiento", "texto": "Si se le aplica el vector de desplazamiento v = (5, -4),"},
            {"etiqueta": "Pregunta", "texto": "¿cuál es la nueva posición del punto? (formato (x, y))"},
        ],
    },
    "P-MA07-15-A": {
        "pregunta_id": "P-MA07-15-A",
        "fundamentacion": "Separa los datos de la muestra aleatoria de la pregunta de estimación porcentual.",
        "segmentos": [
            {"etiqueta": "Muestra", "texto": "En una muestra aleatoria de 50 estudiantes de un liceo, 15 usan bicicleta para ir a clases."},
            {"etiqueta": "Pregunta", "texto": "¿Qué porcentaje de la población del liceo se estima que usa bicicleta?"},
        ],
    },
    "P-MA02-22-A": {
        "pregunta_id": "P-MA02-22-A",
        "fundamentacion": "Separa la clave del pictograma, los 4 dibujos del parque y la pregunta total.",
        "segmentos": [
            {"etiqueta": "Clave", "texto": "En un pictograma de árboles plantados, cada dibujo de árbol representa 2 árboles."},
            {"etiqueta": "Datos y pregunta", "texto": "Si en el parque hay 4 dibujos de árbol, ¿cuántos árboles se plantaron en total?"},
        ],
    },
    "P-MA04-26-A": {
        "pregunta_id": "P-MA04-26-A",
        "fundamentacion": "Separa el total de giros de la ruleta, los resultados conocidos y la pregunta por Amarillo.",
        "segmentos": [
            {"etiqueta": "Experimento", "texto": "Se gira una ruleta dividida en 4 colores (Rojo, Azul, Verde, Amarillo) 24 veces."},
            {"etiqueta": "Datos conocidos", "texto": "La tabla muestra: Rojo = 7, Azul = 5, Verde = 8."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas veces salió Amarillo?"},
        ],
    },
    "P-MA05-18-A": {
        "pregunta_id": "P-MA05-18-A",
        "fundamentacion": "Separa las medidas del triángulo y su rotación de la pregunta por el lado mayor.",
        "segmentos": [
            {"etiqueta": "Figura y rotación", "texto": "Un triángulo con lados de 3 cm, 4 cm y 5 cm se rota 90° en una cuadrícula."},
            {"etiqueta": "Pregunta", "texto": "¿Cuánto mide su lado más largo después de la rotación? (escribe solo el número en cm)"},
        ],
    },
    "P-MA06-24-A": {
        "pregunta_id": "P-MA06-24-A",
        "fundamentacion": "Separa el total de estudiantes y porcentajes de la pregunta por Básquetbol.",
        "segmentos": [
            {"etiqueta": "Datos del gráfico", "texto": "Un gráfico circular muestra las preferencias deportivas de 80 estudiantes: Fútbol 50%, Básquetbol 25% y Vóleibol 25%."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos estudiantes prefieren Básquetbol?"},
        ],
    },
    "P-MA03-23-A": {
        "pregunta_id": "P-MA03-23-A",
        "fundamentacion": "Separa el listado de respuestas recolectadas de la pregunta por la frecuencia de Pera.",
        "segmentos": [
            {"etiqueta": "Respuestas", "texto": "En una encuesta de fruta favorita se anotaron estas respuestas: Pera, Manzana, Pera, Uva, Manzana, Pera, Uva, Pera."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la frecuencia de Pera en la tabla?"},
        ],
    },
    "P-MA03-15-B": {
        "pregunta_id": "P-MA03-15-B",
        "fundamentacion": "Separa la composición de la red plana de la pregunta por el cuerpo 3D resultante.",
        "segmentos": [
            {"etiqueta": "Composición de la red", "texto": "Una red (plantilla) está formada por 1 cuadrado en el centro y 4 triángulos pegados a cada lado del cuadrado."},
            {"etiqueta": "Pregunta", "texto": "Al doblarla y cerrarla, ¿qué figura 3D se forma?"},
        ],
    },
    "P-MA07-18-A": {
        "pregunta_id": "P-MA07-18-A",
        "fundamentacion": "Separa los resultados de los 40 lanzamientos de la pregunta por frecuencia relativa porcentual.",
        "segmentos": [
            {"etiqueta": "Datos del experimento", "texto": "Al lanzar una tapa de botella 40 veces, cayó boca arriba 12 veces y boca abajo 28 veces."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la frecuencia relativa (en porcentaje) de caer boca arriba?"},
        ],
    },
    "P-MA01-13-A": {
        "pregunta_id": "P-MA01-13-A",
        "fundamentacion": "Separa la ubicación de cada juguete en la mesa de la pregunta por el lado derecho.",
        "segmentos": [
            {"etiqueta": "Ubicación", "texto": "En una fila de tres juguetes sobre la mesa, el auto está al medio, la pelota está a tu izquierda y el oso está a tu derecha."},
            {"etiqueta": "Pregunta", "texto": "¿Qué juguete está a tu derecha?"},
        ],
    },
    "P-MA05-24-A": {
        "pregunta_id": "P-MA05-24-A",
        "fundamentacion": "Separa el lanzamiento del dado, la pregunta de posibilidad y las cuatro opciones.",
        "segmentos": [
            {"etiqueta": "Situación", "texto": "Al lanzar un dado común numerado del 1 al 6,"},
            {"etiqueta": "Pregunta", "texto": "¿cómo describirías la posibilidad de obtener el número 7?"},
            {"etiqueta": "Opciones", "texto": "Responde: seguro, posible, poco posible o imposible."},
        ],
    },
    "P-MA04-26-B": {
        "pregunta_id": "P-MA04-26-B",
        "fundamentacion": "Separa los 10 resultados obtenidos en el dado de la pregunta por la cara con frecuencia 0.",
        "segmentos": [
            {"etiqueta": "Resultados", "texto": "Al lanzar un dado común de 6 caras 10 veces, salieron los números: 2, 5, 2, 1, 6, 4, 2, 5, 1, 4."},
            {"etiqueta": "Pregunta", "texto": "¿Qué cara del dado tuvo frecuencia 0 en este experimento?"},
        ],
    },
    "P-MA08-15-A": {
        "pregunta_id": "P-MA08-15-A",
        "fundamentacion": "Separa el dato del percentil 75 de la pregunta por el porcentaje menor o igual.",
        "segmentos": [
            {"etiqueta": "Dato", "texto": "En una prueba nacional, el puntaje de Camila se ubicó en el percentil 75."},
            {"etiqueta": "Pregunta", "texto": "¿Qué porcentaje de los estudiantes obtuvo un puntaje menor o igual al de Camila?"},
        ],
    },
    "P-MA01-20-A": {
        "pregunta_id": "P-MA01-20-A",
        "fundamentacion": "Separa la clave y conteos del pictograma de la pregunta comparativa.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "En un pictograma de libros leídos (cada dibujo de libro vale 1 libro), Ana tiene 7 dibujos y Luis tiene 4 dibujos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos libros más leyó Ana que Luis?"},
        ],
    },
    "P-MA06-23-B": {
        "pregunta_id": "P-MA06-23-B",
        "fundamentacion": "Separa el resultado de los primeros 5 lanzamientos de la pregunta sobre el sexto.",
        "segmentos": [
            {"etiqueta": "Situación previa", "texto": "Al lanzar una moneda equilibrada 5 veces seguidas salió siempre Cara."},
            {"etiqueta": "Pregunta", "texto": "En el sexto lanzamiento, ¿qué resultado es más probable: Cara, Sello o ambos igual?"},
        ],
    },
    "P-MA06-21-A": {
        "pregunta_id": "P-MA06-21-A",
        "fundamentacion": "Separa la configuración de paralelas y transversal de la pregunta por el ángulo alterno interno.",
        "segmentos": [
            {"etiqueta": "Configuración", "texto": "Dos rectas paralelas son cortadas por una recta transversal."},
            {"etiqueta": "Pregunta", "texto": "Si un ángulo agudo formado mide 65°, ¿cuántos grados mide un ángulo alterno interno con él?"},
        ],
    },
    "P-MA03-24-A": {
        "pregunta_id": "P-MA03-24-A",
        "fundamentacion": "Separa las 5 sumas obtenidas de la pregunta por el punto medio entre menor y mayor.",
        "segmentos": [
            {"etiqueta": "Resultados", "texto": "Al lanzar dos dados 5 veces, se obtuvieron las siguientes sumas: 8, 4, 10, 6, 7."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el punto medio entre el menor y el mayor resultado obtenido?"},
        ],
    },
    "P-MA07-18-B": {
        "pregunta_id": "P-MA07-18-B",
        "fundamentacion": "Separa los datos del giro de ruleta de la pregunta por frecuencia relativa en decimal.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "En un experimento se giró una ruleta 25 veces y salió el color azul 10 veces."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es la frecuencia relativa de azul expresada como número decimal?"},
        ],
    },
    "P-MA08-15-B": {
        "pregunta_id": "P-MA08-15-B",
        "fundamentacion": "Separa el contexto del diagrama de cajón de la pregunta por el porcentaje entre Q1 y Q3.",
        "segmentos": [
            {"etiqueta": "Contexto", "texto": "En un diagrama de cajón,"},
            {"etiqueta": "Pregunta", "texto": "¿qué porcentaje aproximado de los datos se concentra dentro de la caja (entre el primer cuartil Q1 y el tercer cuartil Q3)?"},
        ],
    },
    "P-MA01-19-A": {
        "pregunta_id": "P-MA01-19-A",
        "fundamentacion": "Separa los datos de conteo de frutas de la pregunta por Plátano.",
        "segmentos": [
            {"etiqueta": "Tabla de conteo", "texto": "En una tabla de conteo sobre frutas favoritas, Manzana tiene |||| (4 palotes) y Plátano tiene |||||| (6 palotes)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos niños eligieron Plátano?"},
        ],
    },
    "P-MA02-20-B": {
        "pregunta_id": "P-MA02-20-B",
        "fundamentacion": "Separa los conteos por cara del dado de la pregunta por la cara más frecuente.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "Al lanzar un dado, la tabla de conteo muestra: cara 1 salió 2 veces, cara 2 salió 4 veces y cara 6 salió 1 vez."},
            {"etiqueta": "Pregunta", "texto": "¿Qué cara del dado salió más veces?"},
        ],
    },
    "P-MA07-12-A": {
        "pregunta_id": "P-MA07-12-A",
        "fundamentacion": "Separa la definición del rayo/segmento de las tres opciones de respuesta.",
        "segmentos": [
            {"etiqueta": "Pregunta", "texto": "En un triángulo, ¿cómo se llama el rayo o segmento que divide un ángulo interior en dos ángulos exactamente iguales?"},
            {"etiqueta": "Opciones", "texto": "(altura, bisectriz o mediana)"},
        ],
    },
    "P-MA07-19-A": {
        "pregunta_id": "P-MA07-19-A",
        "fundamentacion": "Separa el lanzamiento del dado con la condición ≤ 2 de la indicación de fracción irreducible.",
        "segmentos": [
            {"etiqueta": "Pregunta", "texto": "Al lanzar un dado común de 6 caras, ¿cuál es la probabilidad teórica de obtener un número menor o igual que 2?"},
            {"etiqueta": "Formato", "texto": "Responde como fracción irreducible."},
        ],
    },
    "P-MA05-24-B": {
        "pregunta_id": "P-MA05-24-B",
        "fundamentacion": "Separa el contenido de la bolsa de la pregunta sobre posibilidad cualitativa.",
        "segmentos": [
            {"etiqueta": "Bolsa", "texto": "En una bolsa hay 9 bolitas rojas y 1 bolita azul."},
            {"etiqueta": "Pregunta", "texto": "Si sacas una bolita sin mirar, ¿es 'seguro', 'poco posible' o 'imposible' sacar la bolita azul?"},
        ],
    },
    # =========================================================================
    # SUBLOTE 2.2.6 (24 preguntas extensas: 49 a 72)
    # =========================================================================
    "P-MA06-12-A": {
        "pregunta_id": "P-MA06-12-A",
        "fundamentacion": "Separa las medidas de los tres lados de la pregunta de clasificación y opciones.",
        "segmentos": [
            {"etiqueta": "Medidas", "texto": "Un triángulo tiene lados que miden 5 cm, 5 cm y 8 cm."},
            {"etiqueta": "Pregunta", "texto": "Según la medida de sus lados, ¿qué tipo de triángulo es? (equilátero, isósceles o escaleno)"},
        ],
    },
    "P-MA04-24-B": {
        "pregunta_id": "P-MA04-24-B",
        "fundamentacion": "Separa la cantidad de pisos y cubitos por piso de la pregunta de volumen.",
        "segmentos": [
            {"etiqueta": "Composición", "texto": "Un cubo grande está formado por 3 pisos iguales, y cada piso tiene 9 cubitos unitarios."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el volumen del cubo grande en unidades de cubo?"},
        ],
    },
    "P-MA06-21-B": {
        "pregunta_id": "P-MA06-21-B",
        "fundamentacion": "Separa el ángulo superior y la igualdad de los basales de la pregunta final.",
        "segmentos": [
            {"etiqueta": "Datos del triángulo", "texto": "En un triángulo isósceles, el ángulo superior mide 40° y los otros dos ángulos (basales) miden lo mismo."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos grados mide cada ángulo basal?"},
        ],
    },
    "P-MA01-18-B": {
        "pregunta_id": "P-MA01-18-B",
        "fundamentacion": "Separa el largo de ambas cintas en clips de la pregunta comparativa.",
        "segmentos": [
            {"etiqueta": "Medidas en clips", "texto": "Una cinta amarilla mide 4 clips de largo y una cinta celeste mide 7 clips iguales de largo."},
            {"etiqueta": "Pregunta", "texto": "¿Qué cinta es MÁS LARGA: la amarilla o la celeste?"},
        ],
    },
    "P-MA02-20-A": {
        "pregunta_id": "P-MA02-20-A",
        "fundamentacion": "Separa los conteos de Cara y Sello de la pregunta por el total de lanzamientos.",
        "segmentos": [
            {"etiqueta": "Registro", "texto": "Sofía lanzó una moneda varias veces y registró en su tabla: Cara salió 7 veces y Sello salió 5 veces."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas veces lanzó la moneda en total?"},
        ],
    },
    "P-MA03-17-A": {
        "pregunta_id": "P-MA03-17-A",
        "fundamentacion": "Separa la descripción del movimiento de las manecillas de la pregunta con opciones.",
        "segmentos": [
            {"etiqueta": "Situación", "texto": "Cuando las manecillas de un reloj se mueven marcando la hora alrededor del centro,"},
            {"etiqueta": "Pregunta", "texto": "¿qué movimiento realizan: traslación, reflexión o rotación?"},
        ],
    },
    "P-MA05-25-A": {
        "pregunta_id": "P-MA05-25-A",
        "fundamentacion": "Separa la distribución de los 8 sectores de la ruleta de la pregunta de probabilidad.",
        "segmentos": [
            {"etiqueta": "Ruleta", "texto": "Una ruleta está dividida en 8 sectores iguales: 5 son verdes, 2 son amarillos y 1 es rojo."},
            {"etiqueta": "Pregunta", "texto": "Al girarla, ¿qué color es más probable que salga?"},
        ],
    },
    "P-MA05-19-A": {
        "pregunta_id": "P-MA05-19-A",
        "fundamentacion": "Separa el objeto a medir de las tres opciones de unidades estandarizadas.",
        "segmentos": [
            {"etiqueta": "Objeto a medir", "texto": "Para medir el grosor de una moneda de 100 pesos,"},
            {"etiqueta": "Pregunta", "texto": "¿qué unidad estandarizada es más adecuada: metros (m), centímetros (cm) o milímetros (mm)?"},
        ],
    },
    "P-MA02-21-B": {
        "pregunta_id": "P-MA02-21-B",
        "fundamentacion": "Separa el total de lanzamientos, la barra de Cara conocida y la pregunta por Sello.",
        "segmentos": [
            {"etiqueta": "Total", "texto": "Mateo lanzó una moneda 10 veces y graficó los resultados."},
            {"etiqueta": "Dato conocido", "texto": "La barra de Cara llegó hasta 6."},
            {"etiqueta": "Pregunta", "texto": "¿Hasta qué número debe llegar la barra de Sello?"},
        ],
    },
    "P-MA01-19-B": {
        "pregunta_id": "P-MA01-19-B",
        "fundamentacion": "Separa los votos de Rojo y Azul de la pregunta por el total.",
        "segmentos": [
            {"etiqueta": "Votos", "texto": "Un curso votó por su color favorito usando bloques: Rojo tiene 5 bloques y Azul tiene 3 bloques."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos votos se registraron en total?"},
        ],
    },
    "P-MA02-19-B": {
        "pregunta_id": "P-MA02-19-B",
        "fundamentacion": "Separa el largo de ambas cintas de la pregunta al unirlas en línea recta.",
        "segmentos": [
            {"etiqueta": "Medidas", "texto": "Una cinta mide 15 cm y otra cinta mide 12 cm."},
            {"etiqueta": "Pregunta", "texto": "Si las pones una seguida de la otra en línea recta, ¿cuántos centímetros miden en total?"},
        ],
    },
    "P-MA03-17-B": {
        "pregunta_id": "P-MA03-17-B",
        "fundamentacion": "Separa la descripción del movimiento del libro de las tres opciones de respuesta.",
        "segmentos": [
            {"etiqueta": "Acción", "texto": "Si empujas un libro en línea recta sobre una mesa sin girarlo ni voltearlo,"},
            {"etiqueta": "Pregunta", "texto": "¿qué movimiento hiciste: traslación, reflexión o rotación?"},
        ],
    },
    "P-MA05-17-A": {
        "pregunta_id": "P-MA05-17-A",
        "fundamentacion": "Separa la propiedad del ángulo recto en el rectángulo de la pregunta de clasificación.",
        "segmentos": [
            {"etiqueta": "Observación", "texto": "En un rectángulo, dos lados que se juntan en un vértice forman un ángulo recto (90°)."},
            {"etiqueta": "Pregunta", "texto": "¿Esos dos lados son paralelos o perpendiculares?"},
        ],
    },
    "P-MA06-18-B": {
        "pregunta_id": "P-MA06-18-B",
        "fundamentacion": "Separa las dimensiones de la caja de la pregunta por su área superficial total.",
        "segmentos": [
            {"etiqueta": "Dimensiones", "texto": "Una caja con forma de paralelepípedo mide 5 cm de largo, 3 cm de ancho y 2 cm de alto."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el área de su superficie total en cm²?"},
        ],
    },
    "P-MA08-13-A": {
        "pregunta_id": "P-MA08-13-A",
        "fundamentacion": "Separa la transformación de reflexión del punto P y la pregunta por las coordenadas P'.",
        "segmentos": [
            {"etiqueta": "Transformación", "texto": "Si reflejas el punto P(4, -3) respecto del eje X en el plano cartesiano,"},
            {"etiqueta": "Pregunta", "texto": "¿cuáles son las coordenadas de su imagen P'? (formato (x, y))"},
        ],
    },
    "P-MA03-22-B": {
        "pregunta_id": "P-MA03-22-B",
        "fundamentacion": "Separa las masas puestas en la balanza de la pregunta por el total en kilogramos.",
        "segmentos": [
            {"etiqueta": "Productos", "texto": "En una balanza hay dos bolsas de azúcar de 500 g cada una y una bolsa de sal de 1 kg."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos kilogramos hay en total en la balanza?"},
        ],
    },
    "P-MA08-12-B": {
        "pregunta_id": "P-MA08-12-B",
        "fundamentacion": "Separa el largo de la escalera y la distancia al muro de la pregunta por la altura.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "Una escalera de 13 m se apoya contra un muro vertical con su base a 5 m del muro."},
            {"etiqueta": "Pregunta", "texto": "¿A qué altura del muro llega la escalera en metros?"},
        ],
    },
    "P-MA02-04-A": {
        "pregunta_id": "P-MA02-04-A",
        "fundamentacion": "Separa el referente de mitad llena de la pregunta de estimación del frasco completo.",
        "segmentos": [
            {"etiqueta": "Referente", "texto": "Un frasco tiene 20 botones y está lleno hasta la mitad."},
            {"etiqueta": "Pregunta", "texto": "Si se llena completo, ¿cuál es la mejor estimación de botones: 15, 40 o 90?"},
        ],
    },
    "P-MA02-06-A": {
        "pregunta_id": "P-MA02-06-A",
        "fundamentacion": "Separa la indicación de la estrategia mental de la pregunta por el resultado final.",
        "segmentos": [
            {"etiqueta": "Estrategia", "texto": "Usa la estrategia 'uno más, uno menos' para calcular mentalmente 9 + 7 (transformándolo en 10 + ___)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es el resultado final?"},
        ],
    },
    "P-MA06-16-B": {
        "pregunta_id": "P-MA06-16-B",
        "fundamentacion": "Separa la configuración de dos rectas que se cortan de la pregunta por el opuesto por el vértice.",
        "segmentos": [
            {"etiqueta": "Configuración", "texto": "Dos rectas se cortan formando una X."},
            {"etiqueta": "Pregunta", "texto": "Si uno de los ángulos mide 115°, ¿cuántos grados mide el ángulo opuesto por el vértice a él?"},
        ],
    },
    "P-MA07-12-B": {
        "pregunta_id": "P-MA07-12-B",
        "fundamentacion": "Separa la medida del ángulo y el trazado de bisectriz de la pregunta final.",
        "segmentos": [
            {"etiqueta": "Dato", "texto": "Si un ángulo mide 76° y trazas su bisectriz,"},
            {"etiqueta": "Pregunta", "texto": "¿cuánto mide cada uno de los dos ángulos nuevos en grados? (escribe solo el número)"},
        ],
    },
    "P-MA05-22-B": {
        "pregunta_id": "P-MA05-22-B",
        "fundamentacion": "Separa las tres medidas dadas del paralelogramo de la pregunta por el área.",
        "segmentos": [
            {"etiqueta": "Medidas", "texto": "Un paralelogramo tiene una base de 9 cm, un lado inclinado de 6 cm y una altura perpendicular de 4 cm."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es su área en cm²?"},
        ],
    },
    "P-MA08-11-B": {
        "pregunta_id": "P-MA08-11-B",
        "fundamentacion": "Separa las dimensiones del cilindro de la pregunta de volumen con π ≈ 3,14.",
        "segmentos": [
            {"etiqueta": "Dimensiones", "texto": "Un tarro cilíndrico tiene un radio basal de 5 cm y una altura de 10 cm."},
            {"etiqueta": "Pregunta", "texto": "Usando π ≈ 3,14, ¿cuál es su volumen aproximado en cm³?"},
        ],
    },
    "P-MA03-15-A": {
        "pregunta_id": "P-MA03-15-A",
        "fundamentacion": "Separa la acción de desarmar la caja cúbica de la pregunta por la cantidad de cuadrados.",
        "segmentos": [
            {"etiqueta": "Acción", "texto": "Si desarmas una caja con forma de cubo para dejarla plana como una red (plantilla),"},
            {"etiqueta": "Pregunta", "texto": "¿cuántos cuadrados iguales verás en total?"},
        ],
    },
    # =========================================================================
    # SUBLOTE 2.2.7 (24 preguntas extensas: 73 a 96 — cierre de enunciados extensos)
    # =========================================================================
    "P-MA05-19-B": {
        "pregunta_id": "P-MA05-19-B",
        "fundamentacion": "Separa las dos marcas en la regla de la pregunta por la longitud en milímetros.",
        "segmentos": [
            {"etiqueta": "Lectura en regla", "texto": "Un clip se apoya en una regla desde la marca de 3 cm hasta la marca de 6 cm y 5 mm."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos milímetros mide el clip en total?"},
        ],
    },
    "P-MA03-18-B": {
        "pregunta_id": "P-MA03-18-B",
        "fundamentacion": "Separa la acción de doblar el ángulo recto de la pregunta por la medida de cada mitad.",
        "segmentos": [
            {"etiqueta": "Acción", "texto": "Si doblas exactamente por la mitad un ángulo recto de 90°,"},
            {"etiqueta": "Pregunta", "texto": "¿cuántos grados mide cada uno de los ángulos nuevos que se forman?"},
        ],
    },
    "P-MA02-09-A": {
        "pregunta_id": "P-MA02-09-A",
        "fundamentacion": "Separa la cantidad inicial y los libros nuevos de la pregunta por el total.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "En una biblioteca escolar hay 34 libros de cuentos y llegan 25 libros nuevos."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos libros de cuentos hay ahora en total?"},
        ],
    },
    "P-MA03-18-A": {
        "pregunta_id": "P-MA03-18-A",
        "fundamentacion": "Separa el referente de la esquina del cuaderno de la pregunta por los grados.",
        "segmentos": [
            {"etiqueta": "Referente", "texto": "Una esquina de una hoja de cuaderno rectangular forma un ángulo recto."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos grados mide aproximadamente un ángulo recto?"},
        ],
    },
    "P-MA05-21-B": {
        "pregunta_id": "P-MA05-21-B",
        "fundamentacion": "Separa el perímetro objetivo de la medida del largo y la pregunta por el ancho.",
        "segmentos": [
            {"etiqueta": "Perímetro", "texto": "Se quiere construir un rectángulo cuyo perímetro sea 20 cm."},
            {"etiqueta": "Largo y pregunta", "texto": "Si su largo mide 7 cm, ¿cuántos centímetros debe medir su ancho?"},
        ],
    },
    "P-MA08-13-B": {
        "pregunta_id": "P-MA08-13-B",
        "fundamentacion": "Separa la rotación de 180° del punto A de la pregunta por las coordenadas de la imagen.",
        "segmentos": [
            {"etiqueta": "Transformación", "texto": "Si rotas el punto A(2, 5) en 180° alrededor del origen (0, 0),"},
            {"etiqueta": "Pregunta", "texto": "¿cuáles son las coordenadas de su imagen A'? (formato (x, y))"},
        ],
    },
    "P-MA02-16-B": {
        "pregunta_id": "P-MA02-16-B",
        "fundamentacion": "Separa las características de la caja de zapatos de la pregunta entre dos cuerpos 3D.",
        "segmentos": [
            {"etiqueta": "Características", "texto": "Una caja de zapatos tiene 6 caras planas con forma de rectángulo y NO rueda."},
            {"etiqueta": "Pregunta", "texto": "¿Se parece a un paralelepípedo o a una esfera?"},
        ],
    },
    "P-MA02-10-B": {
        "pregunta_id": "P-MA02-10-B",
        "fundamentacion": "Separa la situación inicial y final de la caja de la pregunta con la ecuación.",
        "segmentos": [
            {"etiqueta": "Situación", "texto": "En una caja había 24 fichas y se agregaron algunas más hasta completar 39."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántas fichas se agregaron? (24 + ___ = 39)"},
        ],
    },
    "P-MA03-19-B": {
        "pregunta_id": "P-MA03-19-B",
        "fundamentacion": "Separa inicio y duración del proyecto de la información del mes de abril y la pregunta.",
        "segmentos": [
            {"etiqueta": "Inicio y duración", "texto": "Un proyecto escolar comienza el 28 de abril y dura 5 días."},
            {"etiqueta": "Calendario y pregunta", "texto": "Si abril tiene 30 días, ¿qué día de mayo termina el proyecto?"},
        ],
    },
    "P-MA03-10-A": {
        "pregunta_id": "P-MA03-10-A",
        "fundamentacion": "Separa el precio del lápiz del pago con $500 y la pregunta por el vuelto.",
        "segmentos": [
            {"etiqueta": "Precio", "texto": "Un lápiz pasta cuesta $320."},
            {"etiqueta": "Pago y pregunta", "texto": "Si pagas con una moneda de $500, ¿cuánto dinero recibes de vuelto? (Escribe solo el número)"},
        ],
    },
    "P-MA07-06-A": {
        "pregunta_id": "P-MA07-06-A",
        "fundamentacion": "Separa la definición de la variable n de la frase verbal a traducir.",
        "segmentos": [
            {"etiqueta": "Variable", "texto": "Un número entero se representa por n."},
            {"etiqueta": "Pregunta", "texto": "¿Cómo se escribe en lenguaje algebraico 'el triple de un número disminuido en 7'?"},
        ],
    },
    "P-MA08-17-A": {
        "pregunta_id": "P-MA08-17-A",
        "fundamentacion": "Separa las opciones de platos y postres de la pregunta por la cantidad de menús distintos.",
        "segmentos": [
            {"etiqueta": "Opciones", "texto": "Para armar un menú se puede elegir 1 de 3 platos de fondo y 1 de 4 postres."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos menús distintos se pueden formar?"},
        ],
    },
    "P-MA01-03-B": {
        "pregunta_id": "P-MA01-03-B",
        "fundamentacion": "Separa la agrupación de manzanas en la bandeja de la pregunta por el número total.",
        "segmentos": [
            {"etiqueta": "Datos", "texto": "En una bandeja hay una fila de 10 manzanas y 4 manzanas sueltas al lado."},
            {"etiqueta": "Pregunta", "texto": "¿Qué número representa el total de manzanas?"},
        ],
    },
    "P-MA02-18-B": {
        "pregunta_id": "P-MA02-18-B",
        "fundamentacion": "Separa la hora de inicio y duración de la pregunta por la hora de término.",
        "segmentos": [
            {"etiqueta": "Horario", "texto": "Una clase de música empieza a las 3:30 y dura media hora."},
            {"etiqueta": "Pregunta", "texto": "¿Qué hora marcará el reloj digital cuando termine la clase?"},
        ],
    },
    "P-MA02-13-A": {
        "pregunta_id": "P-MA02-13-A",
        "fundamentacion": "Separa la pregunta sobre la comparación entre expresiones de los tres símbolos permitidos.",
        "segmentos": [
            {"etiqueta": "Pregunta", "texto": "¿Qué símbolo debes escribir entre las dos expresiones para que sea verdadero: 8 + 6 ___ 15?"},
            {"etiqueta": "Formato", "texto": "(Responde con =, > o <)."},
        ],
    },
    "P-MA04-16-B": {
        "pregunta_id": "P-MA04-16-B",
        "fundamentacion": "Separa el punto de vista sobre el cono de la pregunta por la figura 2D observada.",
        "segmentos": [
            {"etiqueta": "Punto de vista", "texto": "Si miras un cono (parado sobre su base circular) exactamente de frente, a la altura de tus ojos,"},
            {"etiqueta": "Pregunta", "texto": "¿qué figura 2D ves?"},
        ],
    },
    "P-MA06-19-A": {
        "pregunta_id": "P-MA06-19-A",
        "fundamentacion": "Separa las tres dimensiones de la pecera de la pregunta por el volumen en cm³.",
        "segmentos": [
            {"etiqueta": "Dimensiones", "texto": "Una pecera con forma de paralelepípedo mide 5 cm de largo, 4 cm de ancho y 3 cm de alto."},
            {"etiqueta": "Pregunta", "texto": "¿Cuál es su volumen en cm³?"},
        ],
    },
    "P-MA05-15-B": {
        "pregunta_id": "P-MA05-15-B",
        "fundamentacion": "Separa la historia de los stickers con su ecuación de la pregunta por la cantidad inicial.",
        "segmentos": [
            {"etiqueta": "Situación y ecuación", "texto": "Camila tenía algunos stickers. Regaló 9 y le quedaron 15 (ecuación: x - 9 = 15)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos stickers tenía al inicio?"},
        ],
    },
    "P-MA05-18-B": {
        "pregunta_id": "P-MA05-18-B",
        "fundamentacion": "Separa las medidas de ambos cuadrados de la pregunta sobre congruencia.",
        "segmentos": [
            {"etiqueta": "Medidas", "texto": "Un cuadrado A tiene lados de 4 cm y un cuadrado B tiene lados de 8 cm."},
            {"etiqueta": "Pregunta", "texto": "¿Son figuras congruentes? (responde sí o no)"},
        ],
    },
    "P-MA02-08-A": {
        "pregunta_id": "P-MA02-08-A",
        "fundamentacion": "Separa la acción de no sacar ni guardar lápices de la pregunta por la cantidad restante.",
        "segmentos": [
            {"etiqueta": "Situación", "texto": "En una caja hay 37 lápices y no se saca ni se guarda ninguno más (se resta 0)."},
            {"etiqueta": "Pregunta", "texto": "¿Cuántos lápices quedan en la caja?"},
        ],
    },
    "P-MA02-19-A": {
        "pregunta_id": "P-MA02-19-A",
        "fundamentacion": "Separa el objeto a medir de la pregunta entre centímetros y metros.",
        "segmentos": [
            {"etiqueta": "Objeto a medir", "texto": "Para medir el largo de un lápiz grafito,"},
            {"etiqueta": "Pregunta", "texto": "¿qué unidad estandarizada es más adecuada: centímetros (cm) o metros (m)?"},
        ],
    },
    "P-MA05-07-B": {
        "pregunta_id": "P-MA05-07-B",
        "fundamentacion": "Separa la instrucción de simplificación de la pregunta con su formato.",
        "segmentos": [
            {"etiqueta": "Instrucción", "texto": "Simplifica la fracción 6/8 dividiendo arriba y abajo por 2."},
            {"etiqueta": "Pregunta", "texto": "¿Qué fracción equivalente obtienes? (escribe como a/b)"},
        ],
    },
    "P-MA01-15-B": {
        "pregunta_id": "P-MA01-15-B",
        "fundamentacion": "Separa la acción de trazar con regla inclinada de la pregunta recta o curva.",
        "segmentos": [
            {"etiqueta": "Acción", "texto": "Si dibujas una línea siguiendo el borde de una regla puesta inclinada (en diagonal),"},
            {"etiqueta": "Pregunta", "texto": "¿esa línea es recta o curva?"},
        ],
    },
    "P-MA04-16-A": {
        "pregunta_id": "P-MA04-16-A",
        "fundamentacion": "Separa el punto de vista superior sobre el cilindro de la pregunta por la figura 2D.",
        "segmentos": [
            {"etiqueta": "Punto de vista", "texto": "Si miras un cilindro (como una lata de bebida parada sobre la mesa) exactamente desde arriba,"},
            {"etiqueta": "Pregunta", "texto": "¿qué figura 2D ves?"},
        ],
    },
}
