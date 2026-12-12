"""
Laboratorio 5 - Algoritmo de Dijkstra
Integrantes: Juan Camilo Álvarez Medina (2569416),
             Andry Julieth Enriquez Rodríguez (2559775),
             Karen Dayana Sepúlveda Rendón (2559773)
Docente: Luis Germán Toro Pareja
Grupo: <número de grupo>
Archivo: medir.py - mediciones de tiempo, CSV, gráfica y datos del entorno.
"""

import csv
import os
import platform
import random
import statistics
import sys
import time

import matplotlib.pyplot as plt

from grafo import ARISTAS, construir_grafo
from dijkstra import dijkstra, dijkstra_heap

REPETICIONES = 10
TAMANOS_ALEATORIOS = [50, 100, 500]  # quita el 500 si se demora
ALGORITMOS = {"lineal": dijkstra, "heap": dijkstra_heap}

# Los resultados se guardan en <raíz del proyecto>/resultados, sin importar
# desde dónde se ejecute el script.
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR_RESULTADOS = os.path.join(RAIZ, "resultados")

ESTRUCTURA = ("Grafo no dirigido como lista de adyacencia (diccionario de "
              "listas de tuplas (vecino, peso)). Dos versiones: búsqueda "
              "lineal del mínimo, O(V^2), y cola de prioridad heapq, "
              "O((V+E) log V).")


def generar_grafo(n, semilla=42):
    """
    Propósito: crear un grafo conexo, no dirigido y con pesos positivos.
    Parámetros:
      n: cantidad de nodos.
      semilla: semilla del generador aleatorio (para repetir los mismos grafos).
    Resultado: tupla (grafo, origen, num_aristas), donde origen es "n0".
    Primero une los nodos en cadena (así queda conexo) y luego agrega
    2*n aristas extra al azar, sin repetir.
    """
    rng = random.Random(semilla)
    nodos = [f"n{i}" for i in range(n)]
    grafo = {nd: [] for nd in nodos}
    existentes = set()

    def agregar(u, v):
        """
        Propósito: agregar una arista no dirigida con peso aleatorio positivo.
        Parámetros: u, v, nombres de los dos nodos que se conectan.
        Resultado: actualiza grafo y existentes; no devuelve nada.
        """
                
        w = rng.randint(1, 1000)  # peso positivo
        grafo[u].append((v, w))
        grafo[v].append((u, w))
        existentes.add(frozenset((u, v)))

    # 1) cadena => garantiza que sea conexo
    for i in range(n - 1):
        agregar(nodos[i], nodos[i + 1])

    # 2) aristas extra sin repetir
    maximo = n * (n - 1) // 2 - (n - 1)
    extras = min(2 * n, maximo)
    agregadas = 0
    while agregadas < extras:
        u, v = rng.sample(nodos, 2)
        if frozenset((u, v)) not in existentes:
            agregar(u, v)
            agregadas += 1

    return grafo, nodos[0], len(existentes)


def nodo_mas_lejano(grafo, origen):
    """
    Propósito: encontrar el nodo con mayor distancia al origen.
    Parámetros:
      grafo: diccionario de adyacencia.
      origen: nodo de partida.
    Resultado: nombre del nodo más lejano alcanzable desde el origen.
    Se agrega un nodo suelto temporal como destino; como nunca se alcanza,
    dijkstra recorre todo el grafo y deja en "dist" todas las distancias.
    El nodo temporal se elimina al terminar. Esto se hace antes de medir,
    así que no entra en el tiempo.
    """
    grafo["__nada__"] = []
    try:
        dist = dijkstra(grafo, origen, "__nada__", validar=False)["dist"]
    finally:
        del grafo["__nada__"]
    alcanzables = {n: d for n, d in dist.items()
                   if n != "__nada__" and d != float("inf")}
    return max(alcanzables, key=alcanzables.get)


def medir(funcion, grafo, origen, destino):
    """
    Propósito: medir cuánto se demora un algoritmo de Dijkstra en un grafo.
    Parámetros:
      funcion: dijkstra o dijkstra_heap.
      grafo: diccionario de adyacencia.
      origen, destino: nodos entre los que se calcula la ruta.
    Resultado: diccionario con mediana_ns, promedio_ns, desviacion_ns,
      minimo_ns, maximo_ns, nodos_extraidos, relajaciones y costo.
    Hace una corrida de calentamiento que no se cuenta. Dentro del cronómetro
    solo va la llamada al algoritmo: sin prints, sin generar el grafo y sin
    validar pesos (validar=False, porque el grafo ya se validó al construirlo).
    """
    funcion(grafo, origen, destino, validar=False)  # calentamiento
    tiempos = []
    for _ in range(REPETICIONES):
        t0 = time.perf_counter_ns()
        r = funcion(grafo, origen, destino, validar=False)
        t1 = time.perf_counter_ns()
        tiempos.append(t1 - t0)
    return {
        "mediana_ns": statistics.median(tiempos),
        "promedio_ns": statistics.mean(tiempos),
        "desviacion_ns": statistics.stdev(tiempos),
        "minimo_ns": min(tiempos),
        "maximo_ns": max(tiempos),
        "nodos_extraidos": r["nodos_extraidos"],
        "relajaciones": r["relajaciones"],
        "costo": r["costo"],
    }


def guardar_csv(filas, ruta):
    """
    Propósito: guardar las mediciones en un archivo CSV.
    Parámetros:
      filas: lista de diccionarios, una por (grafo, algoritmo).
      ruta: ruta del archivo CSV de salida.
    Resultado: crea el CSV con encabezado.
    """
    columnas = ["grafo", "algoritmo", "n_vertices", "aristas", "densidad",
                "origen", "destino", "costo", "nodos_extraidos",
                "relajaciones", "mediana_ns", "promedio_ns", "desviacion_ns",
                "minimo_ns", "maximo_ns"]
    with open(ruta, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas)
        w.writeheader()
        w.writerows(filas)


def guardar_entorno(ruta):
    """
    Propósito: guardar los datos del equipo y la configuración de la medición.
    Parámetros: ruta, ruta del archivo .txt de salida.
    Resultado: crea el .txt con SO, procesador, Python, estructura de datos
      y parámetros de la prueba.
    """
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(f"SO: {platform.platform()}\n")
        f.write(f"Procesador: {platform.processor()}\n")
        f.write(f"Python: {sys.version}\n")
        f.write(f"Estructura de datos: {ESTRUCTURA}\n")
        f.write(f"Repeticiones: {REPETICIONES} (más 1 de calentamiento)\n")
        f.write("Grafos: original de 8 nodos (P a nodo más lejano) y "
                f"aleatorios de {TAMANOS_ALEATORIOS} nodos (n0 a nodo más lejano)\n")
        f.write("Destino: nodo más lejano del origen (se recorre todo el grafo)\n")
        f.write("Cronómetro: time.perf_counter_ns(), solo alrededor del algoritmo\n")


def graficar(filas, ruta):
    """
    Propósito: graficar la mediana del tiempo contra el tamaño del grafo.
    Parámetros:
      filas: lista de diccionarios con las mediciones.
      ruta: ruta de la imagen PNG de salida.
    Resultado: guarda la gráfica (tiempo en ms, escala log en Y) y la muestra.
    """
    for nombre in ALGORITMOS:
        datos = [f for f in filas if f["algoritmo"] == nombre]
        plt.plot([f["n_vertices"] for f in datos],
                 [f["mediana_ns"] / 1e6 for f in datos],
                 marker="o", label=f"Mediana ({nombre})")
    plt.yscale("log")
    plt.xlabel("Número de vértices")
    plt.ylabel("Tiempo (ms, escala logarítmica)")
    plt.title("Dijkstra: tiempo vs tamaño del grafo")
    plt.legend()
    plt.grid(True, which="both")
    plt.savefig(ruta, dpi=150)
    plt.show()


if __name__ == "__main__":
    os.makedirs(DIR_RESULTADOS, exist_ok=True)

    print("Hardware/SO:", platform.platform(), "|", platform.processor())
    print("Python:", sys.version)

    # casos: (nombre, grafo, origen, num_aristas) -- todo fuera del cronómetro
    casos = [("original", construir_grafo(ARISTAS), "P", len(ARISTAS))]
    for n in TAMANOS_ALEATORIOS:
        g, o, m = generar_grafo(n)
        casos.append((f"aleatorio_{n}", g, o, m))

    filas = []
    for nombre, grafo, origen, m in casos:
        n = len(grafo)
        destino = nodo_mas_lejano(grafo, origen)
        for alg, funcion in ALGORITMOS.items():
            res = medir(funcion, grafo, origen, destino)
            fila = {
                "grafo": nombre, "algoritmo": alg, "n_vertices": n,
                "aristas": m, "densidad": round(2 * m / (n * (n - 1)), 4),
                "origen": origen, "destino": destino, **res,
            }
            filas.append(fila)
            print(f"{nombre} [{alg}] n={n} aristas={m} destino={destino} "
                  f"costo={res['costo']} extraídos={res['nodos_extraidos']} "
                  f"mediana={res['mediana_ns']:.0f} ns "
                  f"desv={res['desviacion_ns']:.0f} ns")

    guardar_csv(filas, os.path.join(DIR_RESULTADOS, "resultados.csv"))
    guardar_entorno(os.path.join(DIR_RESULTADOS, "entorno.txt"))
    graficar(filas, os.path.join(DIR_RESULTADOS, "grafica_tiempos.png"))