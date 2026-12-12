# Miniproyecto 5 – Optimización de rutas mediante Dijkstra e inteligencia artificial local

## Descripción

Este proyecto consiste en desarrollar una solución computacional para encontrar rutas de costo mínimo mediante el algoritmo de Dijkstra.

Se utiliza como escenario académico un recorrido entre los campus Príncipe y Villa Campestre de la Universidad del Valle, representado mediante un grafo ponderado, no dirigido y con pesos positivos.

Además, se integra un agente de inteligencia artificial local que permite consultar y explicar los resultados obtenidos por el algoritmo implementado en Python.

## Integrantes

- Juan Camilo Álvarez Medina – 2569416
- Andry Julieth Enriquez Rodríguez – 2559775
- Karen Dayana Sepúlveda Rendón – 2559773

Docente: Luis Germán Toro Pareja

## Objetivo general

Implementar y evaluar el algoritmo de Dijkstra para encontrar rutas de costo mínimo en grafos ponderados, analizar su rendimiento e integrar un agente de inteligencia artificial local que explique los resultados obtenidos.

## Alcance del proyecto

- Representación de grafos mediante listas de adyacencia.
- Implementación del algoritmo de Dijkstra desde cero, en dos versiones: búsqueda lineal del mínimo y cola de prioridad (`heapq`).
- Reconstrucción de rutas y cálculo de costos mínimos.
- Registro de distancias, predecesores y datos de ejecución.
- Pruebas con diferentes grafos y puntos de origen y destino.
- Medición del rendimiento del algoritmo en grafos de 8, 50, 100 y 500 vértices.
- Integración de un agente de inteligencia artificial local mediante Ollama.
- Documentación y análisis de resultados.

El docente indicó en clase que el único algoritmo que se implementa es Dijkstra. BFS, DFS, Kruskal, Prim, Fleury y Flujo Máximo se abordan de manera conceptual, sin implementar sus algoritmos.

## Tecnologías utilizadas

- Python 3
- Ollama
- Qwen 2.5 0.5B Instruct
- Git y GitHub
- Matplotlib

## Estructura del proyecto

```
miniproyecto-5-dijkstra/
├── README.md
├── documentacion/    grafo original, pruebas y reparto del trabajo
├── resultados/       CSV, gráfica y datos del equipo de las mediciones
└── src/              código: grafo.py, dijkstra.py, pruebas.py, medir.py
```

Los detalles de cada archivo están en `src/README.md` y `resultados/README.md`.

<!-- Karen: agregar aquí agente_ia.py a la estructura cuando esté integrado en main -->

## Ejecución

### Requisitos

- Python 3 (probado con 3.15.2 en Windows 11).
- `matplotlib`, para la gráfica de las mediciones:

```
py -m pip install matplotlib
```

En Linux o macOS usa `python3` en lugar de `py`.

### Dijkstra, pruebas y mediciones

Desde la raíz del proyecto:

```
py src\pruebas.py    # pruebas de Dijkstra (debe terminar en TODO OK)
py src\medir.py      # mediciones de tiempo, CSV y gráfica en resultados/
```

`medir.py` abre al final la ventana de la gráfica: ciérrala para que el programa termine. Los archivos ya quedan guardados en `resultados/`.

### Agente de IA local

1. Instalar Ollama desde https://ollama.com/download
2. Descargar el modelo: `ollama pull qwen2.5:0.5b-instruct`
3. Probarlo: `ollama run qwen2.5:0.5b-instruct`
4. Verificar que el servicio esté disponible en http://localhost:11434

<!-- Karen: agregar aquí cómo ejecutar el agente (comando y librerías necesarias) y las consultas de prueba -->

## Asignatura

Matemáticas Discretas II

**Universidad del Valle – Sede Tuluá**

**Año:** 2026