# Resultados

Archivos generados por `py src\medir.py`:

| Archivo | Contenido |
|---|---|
| `resultados.csv` | Una fila por grafo y algoritmo: tamaño, aristas, densidad, origen, destino, costo, nodos extraídos, relajaciones, mediana, promedio, desviación, mínimo y máximo (ns). |
| `entorno.txt` | Sistema operativo, procesador, versión de Python, estructura de datos y parámetros de la medición. |
| `grafica_tiempos.png` | Mediana del tiempo contra número de vértices, con escala logarítmica en Y. |

## Protocolo de medición

- Grafos: el original de 8 nodos y grafos aleatorios conexos de 50, 100 y 500 nodos (semilla 42, pesos enteros entre 1 y 1000).
- El grafo se genera antes del cronómetro y se usa exactamente el mismo para las dos versiones.
- El destino es el nodo más lejano del origen, para que el algoritmo recorra todo el grafo.
- Una corrida de calentamiento y 10 repeticiones medidas con `time.perf_counter_ns()`, sin imprimir nada dentro de lo medido.

## Medianas obtenidas (equipo del grupo, Windows 11, Python 3.15.2)

| Grafo | Lineal | Heap |
|---|---|---|
| Original (8 nodos) | 0,012 ms | 0,009 ms |
| 50 nodos | 0,194 ms | 0,091 ms |
| 100 nodos | 0,852 ms | 0,165 ms |
| 500 nodos | 8,43 ms | 0,836 ms |

Los tiempos dependen del equipo. En todos los grafos las dos versiones dieron el mismo costo.