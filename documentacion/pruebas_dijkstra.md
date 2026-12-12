# Pruebas del algoritmo de Dijkstra

## Objetivo
Comprobar que la implementación de Dijkstra encuentre rutas de costo mínimo entre diferentes vértices del grafo.

## Pruebas previstas

| Prueba | Descripción | Resultado esperado |
|---|---|---|
| 1 | Ruta de P hasta V | P → B → D → F → V, costo 1310 |
| 2 | Ruta de P hasta A | P → A, costo 350 |
| 3 | Ruta de B hasta V | Encontrar la ruta de menor costo |
| 4 | Ruta de C hasta E | Encontrar la ruta de menor costo |
| 5 | Dos vértices iguales | Costo 0 y ruta formada por el mismo vértice |
| 6 | Destino no alcanzable | Informar que no existe una ruta |
| 7 | Peso negativo | Rechazarlo o informar que no está permitido |

## Registro de resultados

Resultados obtenidos al ejecutar `py src/pruebas.py` con el grafo original. Las dos versiones (lineal y con heap) dieron el mismo resultado en todas las pruebas.

| Prueba | Descripción | Ruta obtenida | Costo | Resultado |
|---|---|---|---|---|
| 1 | P → V | P → B → D → F → V | 1310 | Correcto |
| 2 | P → A | P → A | 350 | Correcto |
| 3 | B → V | B → D → F → V | 790 | Correcto |
| 4 | C → E | C → D → E | 550 | Correcto |
| 5 | P → P (vértices iguales) | P | 0 | Correcto |
| 6 | Destino no alcanzable (P → Z, nodo sin conexiones) | Sin ruta | ∞ | Informó que no hay ruta |
| 7 | Peso negativo | Rechazado | — | Lanzó `ValueError` |

Además se comprobó:

- Los 10 pares sugeridos en el taller (P–V, P–D, A–V, B–F, C–E, D–V, F–A, E–P, A–B, C–P) dieron el mismo costo con las dos versiones.
- Los 64 pares ordenados de vértices del grafo original dieron el mismo costo con las dos versiones (0 diferencias).
- Un origen o destino que no existe en el grafo lanza `ValueError` con un mensaje claro.
