# Código fuente

Implementación del algoritmo de Dijkstra, pruebas y mediciones de tiempo.

| Archivo | Qué hace |
|---|---|
| `grafo.py` | Datos del grafo original (`ARISTAS`) y `construir_grafo()`, que arma la lista de adyacencia y rechaza pesos negativos. |
| `dijkstra.py` | `dijkstra()` (búsqueda lineal del mínimo, O(V²)) y `dijkstra_heap()` (cola de prioridad con `heapq`, O((V+E) log V)). Ambas implementadas desde cero. |
| `pruebas.py` | Pruebas: 10 pares del taller, los 64 pares del grafo original (lineal contra heap), casos especiales, destino inalcanzable y errores. Termina con `RESULTADO: TODO OK` si todo pasa. |
| `medir.py` | Mide tiempos en el grafo original y en grafos aleatorios de 50, 100 y 500 nodos, y guarda el CSV, la gráfica y los datos del equipo en `resultados/`. |

## Requisitos

- Python 3 (probado con 3.15.2 en Windows 11).
- `matplotlib`, solo para la gráfica de `medir.py`:

```
py -m pip install matplotlib
```

En Linux o macOS usa `python3` en lugar de `py`.

## Cómo ejecutar (desde la raíz del proyecto)

```
py src\pruebas.py
py src\medir.py
```

`medir.py` abre al final la ventana de la gráfica: ciérrala para que el programa termine. Los archivos ya quedan guardados en `resultados/` antes de abrirla.

## Cómo usar Dijkstra desde otro programa

Desde la carpeta `src/`:

```python
from grafo import ARISTAS, construir_grafo
from dijkstra import dijkstra

grafo = construir_grafo(ARISTAS)
r = dijkstra(grafo, "P", "V")
print(r["ruta"], r["costo"])   # ['P', 'B', 'D', 'F', 'V'] 1310
```

`dijkstra` (y `dijkstra_heap`, con los mismos parámetros) recibe `grafo`, `origen`, `destino` y devuelve un diccionario con:

| Clave | Contenido |
|---|---|
| `ruta` | Lista de nodos de origen a destino, o `None` si el destino es inalcanzable. |
| `costo` | Costo total (`math.inf` si es inalcanzable). |
| `dist` | Distancias conocidas. Como el algoritmo termina al fijar el destino, solo las de los nodos ya fijados son definitivas. |
| `pred` | Predecesor de cada nodo alcanzado. |
| `nodos_extraidos` | Cuántos nodos se fijaron. |
| `relajaciones` | Cuántas veces se mejoró una distancia. |

Lanzan `ValueError` si el origen o el destino no existen en el grafo o si hay pesos negativos. El parámetro `validar=False` omite la revisión de pesos (se usa al medir tiempos, porque el grafo ya se validó al construirlo).