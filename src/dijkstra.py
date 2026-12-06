"""
Laboratorio 5 - Algoritmo de Dijkstra
Integrantes:Juan Camilo Álvarez Medina (2569416),
            Andry Julieth Enriquez Rodríguez (2559775),
            Karen Dayana Sepúlveda Rendón (2559773)
Docente: Luis Germán Toro Pareja
Grupo: <número de grupo>
Archivo: dijkstra.py - implementaciones del algoritmo (lineal y con heap).
"""

import heapq
import math


def validar_pesos(grafo):
    """
    Propósito: verificar que ninguna arista tenga peso negativo.
    Parámetros: grafo, diccionario {nodo: [(vecino, peso), ...]}.
    Resultado: None si todo está bien; lanza ValueError si hay un peso negativo.
    """
    for u, vecinos in grafo.items():
        for v, w in vecinos:
            if w < 0:
                raise ValueError(f"Peso negativo en arista {u}-{v}: {w}")


def dijkstra(grafo, origen, destino, validar=True):
    """
    Propósito: hallar la ruta de menor costo entre origen y destino.
    Parámetros:
      grafo: diccionario {nodo: [(vecino, peso), ...]}.
      origen, destino: nombres de nodos que deben existir en el grafo.
      validar: si es True revisa pesos negativos antes de correr. Se pone en
               False al medir tiempos (construir_grafo ya valida).
    Resultado: diccionario con
      "ruta": lista de nodos de origen a destino, o None si es inalcanzable.
      "costo": costo total (math.inf si es inalcanzable).
      "dist": distancias conocidas. OJO: el algoritmo termina apenas fija el
              destino, así que solo las distancias de los nodos ya fijados
              son definitivas; las demás pueden ser provisionales.
      "pred": predecesor de cada nodo alcanzado.
      "nodos_extraidos": cuántos nodos se fijaron.
      "relajaciones": cuántas veces se mejoró una distancia.
    Lanza ValueError si origen o destino no existen o hay pesos negativos.
    Complejidad: O(V^2), porque el mínimo se busca con un for.
    """
    if origen not in grafo:
        raise ValueError(f"El nodo de origen '{origen}' no existe en el grafo")
    if destino not in grafo:
        raise ValueError(f"El nodo de destino '{destino}' no existe en el grafo")
    if validar:
        validar_pesos(grafo)

    dist = {n: math.inf for n in grafo}
    dist[origen] = 0
    pred = {}
    visitados = set()
    nodos_extraidos = 0
    relajaciones = 0

    while True:
        # buscar el no visitado con menor distancia
        u, mejor = None, math.inf
        for n in grafo:
            if n not in visitados and dist[n] < mejor:
                u, mejor = n, dist[n]
        if u is None:  # lo que queda es inalcanzable
            break

        visitados.add(u)
        nodos_extraidos += 1

        for v, w in grafo[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pred[v] = u
                relajaciones += 1

        if u == destino:  # ya está fijado, no hace falta seguir
            break

    # reconstruir ruta
    if dist[destino] == math.inf:
        ruta = None
    else:
        ruta = [destino]
        while ruta[-1] != origen:
            ruta.append(pred[ruta[-1]])
        ruta.reverse()

    return {
        "ruta": ruta, "costo": dist[destino],
        "dist": dist, "pred": pred,
        "nodos_extraidos": nodos_extraidos,
        "relajaciones": relajaciones,
    }


def dijkstra_heap(grafo, origen, destino, validar=True):
    """
    Propósito: lo mismo que dijkstra, pero con una cola de prioridad (heapq)
      en vez de buscar el mínimo con un for.
    Parámetros y resultado: idénticos a dijkstra.
    Cómo funciona: cada vez que se mejora una distancia se mete (dist, nodo)
      al heap. Un nodo puede quedar repetido con distancias viejas; al sacarlo
      se descarta si ya estaba fijado ("eliminación perezosa").
    Complejidad: O((V + E) log V).
    Igual que dijkstra, termina al fijar el destino, así que "dist" solo es
    definitivo para los nodos ya fijados.
    """
    if origen not in grafo:
        raise ValueError(f"El nodo de origen '{origen}' no existe en el grafo")
    if destino not in grafo:
        raise ValueError(f"El nodo de destino '{destino}' no existe en el grafo")
    if validar:
        validar_pesos(grafo)

    dist = {n: math.inf for n in grafo}
    dist[origen] = 0
    pred = {}
    visitados = set()
    nodos_extraidos = 0
    relajaciones = 0
    cola = [(0, origen)]

    while cola:
        d, u = heapq.heappop(cola)
        if u in visitados:  # entrada vieja, ya se fijó con menor distancia
            continue
        visitados.add(u)
        nodos_extraidos += 1

        for v, w in grafo[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                pred[v] = u
                relajaciones += 1
                heapq.heappush(cola, (dist[v], v))

        if u == destino:
            break

    if dist[destino] == math.inf:
        ruta = None
    else:
        ruta = [destino]
        while ruta[-1] != origen:
            ruta.append(pred[ruta[-1]])
        ruta.reverse()

    return {
        "ruta": ruta, "costo": dist[destino],
        "dist": dist, "pred": pred,
        "nodos_extraidos": nodos_extraidos,
        "relajaciones": relajaciones,
    }