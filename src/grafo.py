"""
Laboratorio 5 - Algoritmo de Dijkstra
Integrantes: Juan Camilo Álvarez Medina (2569416),
            Andry Julieth Enriquez Rodríguez (2559775),
            Karen Dayana Sepúlveda Rendón (2559773)
Docente: Luis Germán Toro Pareja
Grupo: <número de grupo>
Archivo: grafo.py - datos del grafo original y su construcción.
"""

ARISTAS = [
    ("P", "A", 350), ("P", "B", 520),
    ("A", "C", 400), ("A", "D", 600),
    ("B", "D", 220), ("B", "E", 500),
    ("C", "D", 250), ("C", "F", 450),
    ("D", "F", 180), ("D", "E", 300),
    ("E", "F", 250), ("E", "V", 350),
    ("F", "V", 390),
]


def construir_grafo(aristas):
    """
    Propósito: construir un grafo no dirigido como lista de adyacencia.
    Parámetros: aristas, lista de tuplas (u, v, peso).
    Resultado: diccionario {nodo: [(vecino, peso), ...]}.
    Lanza ValueError si algún peso es negativo.
    """
    grafo = {}
    for u, v, w in aristas:
        if w < 0:
            raise ValueError(f"Peso negativo en arista {u}-{v}: {w}")
        grafo.setdefault(u, []).append((v, w))
        grafo.setdefault(v, []).append((u, w))  # no dirigido
    return grafo