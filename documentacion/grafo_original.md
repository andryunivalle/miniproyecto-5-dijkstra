# Grafo original del proyecto

## Descripción

El proyecto representa una red de rutas entre dos sedes universitarias: Príncipe (P), como punto de origen, y Villa Campestre (V), como destino.

El grafo es no dirigido, ponderado y conexo. Los pesos representan distancias simuladas en metros.

## Vértices

P, A, B, C, D, E, F, V.

## Aristas y pesos

| Arista | Peso |
|---|---:|
| P - A | 350 |
| P - B | 520 |
| A - C | 400 |
| A - D | 600 |
| B - D | 220 |
| B - E | 500 |
| C - D | 250 |
| C - F | 450 |
| D - F | 180 |
| D - E | 300 |
| E - F | 250 |
| E - V | 350 |
| F - V | 390 |

## Ruta óptima esperada

P → B → D → F → V

**Costo total:** 1310 metros simulados.

## Nota

Los pesos son valores sintéticos utilizados con fines académicos. No representan distancias reales entre las sedes.
