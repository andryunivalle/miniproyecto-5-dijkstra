### Implementación de Dijkstra y análisis de rendimiento

Miniproyecto 5 – Matemáticas Discretas II – Universidad del Valle, Sede Tuluá

Parte del informe a cargo de Juan Camilo Álvarez Medina (2569416).

1. Implementación del algoritmo

El grafo se representa como una lista de adyacencia: un diccionario de Python en el que cada vértice guarda una lista de tuplas (vecino, peso). Como el grafo es no dirigido, cada arista se registra en los dos sentidos. La función `construir_grafo()` arma esta estructura a partir de la tabla de aristas y rechaza pesos negativos.

Se implementaron desde cero dos versiones de Dijkstra, ambas con los mismos parámetros (`grafo`, `origen`, `destino`) y el mismo resultado:

| Versión       | Cómo elige el siguiente vértice                            | Complejidad      |
| ------------- | ---------------------------------------------------------- | ---------------- |
| dijkstra      | Búsqueda lineal del vértice no fijado con menor distancia. | O(V²)            |
| dijkstra_heap | Cola de prioridad con heapq, descartando entradas viejas.  | O((V + E) log V) |

La librería `heapq` solo se usa para la cola de prioridad de la segunda versión, como permite el enunciado del taller. Ninguna versión usa librerías que resuelvan directamente el algoritmo.

Ambas funciones devuelven un diccionario con:

* ruta: lista de vértices de origen a destino, o `None` si el destino es inalcanzable.

* costo: costo total de la ruta (infinito si es inalcanzable).

* dist: distancias conocidas. Como el algoritmo termina cuando fija el destino, solo las distancias de los vértices ya fijados son definitivas.

* pred: predecesor de cada vértice alcanzado, usado para reconstruir la ruta.

* nodos_extraidos: cantidad de vértices fijados.

* relajaciones: cantidad de veces que se mejoró una distancia.

Validaciones: las funciones lanzan `ValueError` si el origen o el destino no existen en el grafo o si hay pesos negativos. Esto es coherente con la condición de aplicabilidad del algoritmo: Dijkstra solo garantiza el camino mínimo cuando todos los pesos son no negativos. El parámetro `validar=False` omite la revisión de pesos y se usa únicamente al medir tiempos, porque el grafo ya se validó al construirlo.

2. Pruebas de funcionamiento

Las pruebas están en `src/pruebas.py` y terminan con el mensaje `RESULTADO: TODO OK` cuando todo pasa. Se comprobó lo siguiente:

| Prueba                                                                                  | Resultado                                            |
| --------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Los 10 pares sugeridos en el taller (P–V, P–D, A–V, B–F, C–E, D–V, F–A, E–P, A–B, C–P). | Ruta y costo correctos; las dos versiones coinciden. |
| Los 64 pares ordenados de vértices del grafo original.                                  | 0 diferencias de costo entre las dos versiones.      |
| Casos con resultado conocido: P→A (350), P→P (0, ruta [P]), B→V (790), C→E (550).       | Correctos con las dos versiones.                     |
| Destino inalcanzable (nodo sin conexiones).                                             | Se informa que no existe ruta.                       |
| Peso negativo.                                                                          | Se rechaza con ValueError.                           |
| Origen o destino inexistente.                                                           | Se rechaza con ValueError.                           |

Para el par P→V, el programa obtiene la ruta P → B → D → F → V con costo 1310 m, con 8 nodos extraídos y 8 relajaciones exitosas, lo que coincide con el desarrollo manual de la iteración por iteración.

Cuando hay varias rutas de igual costo se acepta cualquiera de ellas, como indica el taller; por eso la comparación entre versiones se hace sobre el costo y no sobre la ruta exacta.

3. Metodología de medición

El objetivo fue medir cómo cambia el tiempo de ejecución al aumentar el tamaño del grafo y comparar las dos versiones. Se siguió el protocolo del taller:

\- Grafos: el grafo original de 8 vértices (13 aristas) y tres grafos aleatorios de 50, 100 y 500 vértices. Los aleatorios se generan con semilla fija (42), de modo que son reproducibles. Cada uno se construye uniendo todos los vértices en cadena (así queda conexo) y agregando 2n aristas adicionales al azar, sin repetir, con pesos enteros positivos entre 1 y 1000.

\- Mismo grafo para ambas versiones: cada grafo se genera una sola vez, fuera del cronómetro, y se usa exactamente igual para `dijkstra` y `dijkstra_heap`.

\- Destino: se usa como destino el vértice más lejano del origen. Así el algoritmo procesa todos los vértices (nodos extraídos = n en todas las pruebas) y los tiempos son comparables entre tamaños. Con un destino cercano el algoritmo terminaría antes y la medición no reflejaría el caso más exigente.

\- Medición: una ejecución de calentamiento que no se cuenta y 10 repeticiones medidas con `time.perf_counter_ns()`. Dentro del cronómetro solo va la llamada al algoritmo, sin generación del grafo, sin impresión y sin validación de pesos.

\- Estadísticos: se registran mediana, promedio, desviación estándar, mínimo y máximo.

Entorno de la medición: Windows 11, Python 3.15.2 (64 bits), procesador Intel64 Family 6 Model 186 \[completar: nombre comercial del procesador y memoria RAM del equipo\]. La estructura de datos es la lista de adyacencia descrita en la sección 1. La densidad de cada grafo (2m / (n(n−1))) se registra en el CSV.

4. Resultados

Todos los datos están en `resultados/resultados.csv`. Los tiempos son la mediana de 10 repeticiones.

| Grafo     | Vértices | Aristas | Densidad | Costo | Lineal (ms) | Heap (ms) | Lineal / Heap |
| --------- | -------- | ------- | -------- | ----- | ----------- | --------- | ------------- |
| Original  | 8        | 13      | 0,464    | 1310  | 0,0119      | 0,0091    | ×1,3          |
| Aleatorio | 50       | 149     | 0,122    | 1640  | 0,1943      | 0,0915    | ×2,1          |
| Aleatorio | 100      | 299     | 0,060    | 1576  | 0,8524      | 0,1652    | ×5,2          |
| Aleatorio | 500      | 1499    | 0,012    | 2265  | 8,4262      | 0,8356    | ×10,1         |

En todos los grafos las dos versiones obtuvieron el mismo costo, y el número de nodos extraídos fue igual al número de vértices. Las relajaciones exitosas fueron 8, 81, 154 y 780, es decir, aproximadamente 1,6 veces el número de vértices en los grafos aleatorios.

Gráfica de resultados: insertar aquí `resultados/grafica_tiempos.png`: tiempo (ms, escala logarítmica) contra número de vértices, una curva por versión.

Variación de las mediciones (desviación estándar sobre la mediana):

| Grafo        | Lineal | Heap   |
| ------------ | ------ | ------ |
| Original (8) | 16,0 % | 31,5 % |
| 50 vértices  | 4,9 %  | 10,4 % |
| 100 vértices | 18,0 % | 21,6 % |
| 500 vértices | 16,3 % | 14,2 % |

 5. Discusión

Comparación entre versiones. La versión con heap fue más rápida en todos los tamaños, y la ventaja crece con el tamaño del grafo: ×1,3 con 8 vértices, ×2,1 con 50, ×5,2 con 100 y ×10,1 con 500. Esto es coherente con la teoría: la versión lineal recorre todos los vértices para cada selección (O(V²)), mientras que el heap evita ese recorrido y su costo depende de (V + E) log V. Los grafos aleatorios son ralos (densidad entre 0,012 y 0,122, con unas 3 aristas por vértice), que es el caso en el que el heap más ayuda. Con 8 vértices la diferencia es de milésimas de milisegundo y no tiene importancia práctica, por lo que la versión lineal es suficiente para el grafo del ejercicio.

Crecimiento con el tamaño. En la versión lineal, al pasar de 50 a 100 vértices (×2) el tiempo se multiplicó por 4,4, y al pasar de 100 a 500 (×5) por 9,9. En la versión con heap, los factores fueron 1,8 y 5,1. El crecimiento de la versión lineal es claramente mayor que el del heap, y mayor que el lineal en el número de vértices. Sin embargo, de 100 a 500 vértices no se alcanzó el factor ×25 que predice un comportamiento O(V²) exacto. No se investigó la causa; posibles factores son los costos fijos de cada ejecución (crear la tabla de distancias, reconstruir la ruta) y el comportamiento del intérprete de Python con tiempos tan cortos. Con solo cuatro tamaños y un grafo por tamaño no es posible estimar con precisión el exponente de crecimiento, por lo que estos resultados sirven para comparar tendencias y no para verificar una fórmula exacta.

Variaciones importantes. Sí hubo variaciones notables: la desviación estándar estuvo entre 5 % y 32 % de la mediana. La mayor fue la del grafo original con heap (31,5 %), donde cada ejecución dura unos 9 microsegundos y cualquier interrupción del sistema pesa mucho. En los grafos de 100 y 500 vértices la desviación fue de entre 14 % y 22 %. El promedio resultó mayor que la mediana en la versión lineal con 100 y 500 vértices (0,908 ms contra 0,852 ms, y 9,153 ms contra 8,426 ms) por algunas ejecuciones más lentas, y por eso la mediana es el estadístico más confiable. Estas variaciones no cambian las conclusiones, porque la diferencia entre versiones en los grafos grandes (×5 y ×10) es mucho mayor que el ruido observado.

Respuesta a la pregunta orientadora. Dijkstra permite obtener la ruta de menor costo entre Príncipe y Villa Campestre (P → B → D → F → V, 1310 m). Al aumentar el tamaño del grafo, el tiempo de la versión lineal crece rápidamente, mientras que la versión con cola de prioridad crece más despacio y a 500 vértices es unas diez veces más rápida.

6. Limitaciones

* Se midió un solo grafo aleatorio por tamaño (semilla 42), de modo que los resultados dependen de esos grafos concretos y no se puede estimar la variabilidad entre grafos distintos.

* Los tiempos se midieron en un único equipo, con otros procesos del sistema operativo en ejecución que no se controlaron.

* Los grafos aleatorios son ralos (alrededor de 3 aristas por vértice). En grafos muy densos la ventaja del heap podría ser menor; no se probó.

* El tamaño máximo fue de 500 vértices, insuficiente para ajustar con precisión una curva de crecimiento.

* Solo se midió el tiempo de ejecución; no se midió el consumo de memoria.

* Los pesos y las rutas del ejercicio son datos sintéticos (unidades equivalentes a metros), no mediciones reales entre los campus.

* Python es un lenguaje interpretado; los tiempos absolutos serían distintos en otro lenguaje. Lo comparable son las tendencias entre versiones.

 7. Conclusiones

* El algoritmo de Dijkstra, implementado desde cero, encontró correctamente la ruta de menor costo P → B → D → F → V (1310 m) y superó las pruebas de ruta existente, destino inalcanzable, pesos negativos y entradas inexistentes.

* Las dos versiones (búsqueda lineal y heap) produjeron siempre el mismo costo en el grafo original, en los 64 pares de vértices y en los grafos aleatorios.

* La versión con heap fue más eficiente en todos los tamaños probados y su ventaja creció con el número de vértices, hasta ser unas 10 veces más rápida con 500 vértices.

* Dijkstra solo es aplicable con pesos no negativos; por eso la implementación rechaza pesos negativos y lo documenta.

* Los resultados son una comparación de tendencias bajo las condiciones descritas, con las limitaciones indicadas, y no una verificación exacta de las fórmulas de complejidad.
