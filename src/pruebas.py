"""
Laboratorio 5 - Algoritmo de Dijkstra
Integrantes: Juan Camilo Álvarez Medina (2569416),
            Andry Julieth Enriquez Rodríguez (2559775),
            Karen Dayana Sepúlveda Rendón (2559773)
Docente: Luis Germán Toro Pareja
Grupo: <número de grupo>
Archivo: pruebas.py - casos de prueba y validaciones (evidencia para la entrega).
"""

from grafo import ARISTAS, construir_grafo
from dijkstra import dijkstra, dijkstra_heap

PARES = [("P", "V"), ("P", "D"), ("A", "V"), ("B", "F"), ("C", "E"),
         ("D", "V"), ("F", "A"), ("E", "P"), ("A", "B"), ("C", "P")]


def probar_rutas(grafo):
    """
    Propósito: correr los 10 pares del taller con las dos versiones de Dijkstra
      y verificar que den el mismo costo.
    Parámetros: grafo, diccionario de adyacencia del grafo original.
    Resultado: imprime ruta, costo, nodos extraídos y relajaciones de cada par
      y devuelve la cantidad de fallos (0 si todo coincide).
    """
    fallos = 0
    for o, d in PARES:
        a = dijkstra(grafo, o, d)
        b = dijkstra_heap(grafo, o, d)
        igual = a["costo"] == b["costo"]
        fallos += 0 if igual else 1
        print(f"{o}->{d}: {' -> '.join(a['ruta'])} | costo {a['costo']} "
              f"| extraídos {a['nodos_extraidos']} | relajaciones {a['relajaciones']} "
              f"| heap {'igual' if igual else 'DIFERENTE: ' + str(b['costo'])}")
    return fallos


def probar_todos_los_pares(grafo):
    """
    Propósito: comparar dijkstra y dijkstra_heap en todos los pares ordenados.
    Parámetros: grafo, diccionario de adyacencia.
    Resultado: imprime cuántos pares se probaron y devuelve la cantidad de
      pares donde el costo difiere.
    """
    fallos = 0
    total = 0
    for o in grafo:
        for d in grafo:
            total += 1
            if dijkstra(grafo, o, d)["costo"] != dijkstra_heap(grafo, o, d)["costo"]:
                fallos += 1
                print(f"DIFERENCIA en {o}->{d}")
    print(f"Todos los pares: {total} probados, {fallos} diferencias")
    return fallos


CASOS_ESPECIALES = [
    ("P", "A", ["P", "A"], 350),
    ("P", "P", ["P"], 0),
    ("B", "V", ["B", "D", "F", "V"], 790),
    ("C", "E", ["C", "D", "E"], 550),
]


def probar_casos_especiales(grafo):
    """
    Propósito: comprobar casos puntuales con ruta y costo conocidos de antemano
      (ruta de un solo salto, origen igual a destino y dos rutas de referencia).
    Parámetros: grafo, diccionario de adyacencia del grafo original.
    Resultado: imprime ruta, costo, nodos extraídos y relajaciones de cada caso
      con las dos versiones, y devuelve la cantidad de fallos (0 si todo coincide).
    """
    fallos = 0
    for o, d, ruta_esp, costo_esp in CASOS_ESPECIALES:
        for nombre, funcion in (("lineal", dijkstra), ("heap", dijkstra_heap)):
            r = funcion(grafo, o, d)
            ok = r["ruta"] == ruta_esp and r["costo"] == costo_esp
            fallos += 0 if ok else 1
            print(f"{o}->{d} [{nombre}]: {' -> '.join(r['ruta'])} | costo {r['costo']} "
                  f"| extraídos {r['nodos_extraidos']} | relajaciones {r['relajaciones']} "
                  f"| {'OK' if ok else 'FALLO'}")
    return fallos


def probar_inalcanzable(grafo):
    """
    Propósito: comprobar que un nodo sin conexiones se reporta como inalcanzable.
    Parámetros: grafo, diccionario de adyacencia (se le agrega el nodo suelto Z).
    Resultado: imprime el resultado de cada versión y devuelve los fallos.
    """
    grafo["Z"] = []
    fallos = 0
    for nombre, funcion in (("lineal", dijkstra), ("heap", dijkstra_heap)):
        r = funcion(grafo, "P", "Z")
        ok = r["ruta"] is None
        fallos += 0 if ok else 1
        print(f"P->Z [{nombre}]: {'INALCANZABLE' if ok else 'FALLO: devolvió ruta'}")
    return fallos


def probar_errores(grafo):
    """
    Propósito: comprobar que las entradas inválidas lanzan ValueError.
    Parámetros: grafo, diccionario de adyacencia.
    Resultado: imprime el mensaje de cada error capturado y devuelve los fallos.
    """
    casos = [("peso negativo (construir_grafo)",
              lambda: construir_grafo([("X", "Y", -5)]))]
    grafo_neg = {"X": [("Y", -5)], "Y": [("X", -5)]}
    for nombre, funcion in (("lineal", dijkstra), ("heap", dijkstra_heap)):
        casos += [
            (f"peso negativo en dijkstra [{nombre}]",
             lambda f=funcion: f(grafo_neg, "X", "Y")),
            (f"destino inexistente [{nombre}]",
             lambda f=funcion: f(grafo, "P", "Q")),
            (f"origen inexistente [{nombre}]",
             lambda f=funcion: f(grafo, "Q", "P")),
        ]
    fallos = 0
    for nombre, accion in casos:
        try:
            accion()
            fallos += 1
            print(f"FALLO: '{nombre}' no lanzó error")
        except ValueError as e:
            print(f"OK ({nombre}): {e}")
    return fallos


if __name__ == "__main__":
    grafo = construir_grafo(ARISTAS)
    print(grafo)  # P debe tener A y B; V debe tener E y F
    print("\n--- Pares del taller ---")
    fallos = probar_rutas(grafo)
    print("\n--- Comparación lineal vs heap ---")
    fallos += probar_todos_los_pares(grafo)
    print("\n--- Casos especiales ---")
    fallos += probar_casos_especiales(grafo)
    print("\n--- Inalcanzable ---")
    fallos += probar_inalcanzable(grafo)
    print("\n--- Errores ---")
    fallos += probar_errores(grafo)
    print(f"\nRESULTADO: {'TODO OK' if fallos == 0 else str(fallos) + ' FALLOS'}")