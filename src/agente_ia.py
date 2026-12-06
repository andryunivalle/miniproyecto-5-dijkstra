
import requests

# Configuracion del modelo de inteligencia artificial
MODELO = "qwen2.5:0.5b-instruct"
URL_OLLAMA = "http://localhost:11434/api/generate"


# Instrucciones principales del agente
INSTRUCCIONES = """
Eres un agente de inteligencia artificial especializado
en la explicacion del algoritmo de Dijkstra.

Tu funcion es ayudar a los usuarios a comprender
las rutas mas cortas en un grafo.

Debes cumplir estas reglas:

1. Trabajar exclusivamente con el algoritmo de Dijkstra.
2. Explicar las rutas de manera sencilla y ordenada.
3. Utilizar metros como unidad de distancia.
4. No inventar rutas, distancias ni resultados.
5. No afirmar que calculaste una ruta si no recibiste
   los resultados del algoritmo.
6. Si no tienes los datos necesarios, debes indicarlo.
7. Responder siempre en espanol.
"""


def consultar_modelo(pregunta):
    """
    Envia una pregunta al modelo Qwen mediante Ollama.
    """

    prompt = INSTRUCCIONES + "\n\nPregunta del usuario: " + pregunta

    datos = {
        "model": MODELO,
        "prompt": prompt,
        "stream": False
    }

    try:
        respuesta = requests.post(
            URL_OLLAMA,
            json=datos,
            timeout=120
        )

        respuesta.raise_for_status()

        resultado = respuesta.json()

        return resultado["response"]

    except requests.exceptions.ConnectionError:
        return "Error: No se pudo conectar con Ollama."

    except requests.exceptions.Timeout:
        return "Error: El modelo tardo demasiado en responder."

    except requests.exceptions.RequestException as error:
        return f"Error al consultar Ollama: {error}"


def explicar_resultado(origen, destino, ruta, distancia):
    """
    Recibe los resultados calculados por Dijkstra
    y solicita a Qwen que los explique.
    """

    ruta_texto = " -> ".join(ruta)

    prompt = f"""
    Explica de manera sencilla el siguiente resultado
    del algoritmo de Dijkstra.

    Estos datos ya fueron calculados y verificados
    por el algoritmo. No debes modificarlos.

    Origen: {origen}
    Destino: {destino}
    Ruta encontrada: {ruta_texto}
    Distancia total: {distancia} metros.

    Explica el recorrido y la distancia.
    No inventes otros caminos ni cambies los valores.
    Responde en español.
    """

    return consultar_modelo(prompt)


def validar_resultado(origen, destino, ruta, distancia):
    """
    Comprueba que la ruta recibida sea valida
    para el grafo original del proyecto.
    """

    grafo = {
        "P": {"A": 350, "B": 520},
        "A": {"P": 350, "C": 400, "D": 600},
        "B": {"P": 520, "D": 220, "E": 500},
        "C": {"A": 400, "D": 250, "F": 450},
        "D": {"A": 600, "B": 220, "C": 250, "F": 180, "E": 300},
        "E": {"B": 500, "D": 300, "F": 250, "V": 350},
        "F": {"C": 450, "D": 180, "E": 250, "V": 390},
        "V": {"E": 350, "F": 390}
    }

    if not ruta:
        return False

    if ruta[0] != origen or ruta[-1] != destino:
        return False

    costo_calculado = 0

    for i in range(len(ruta) - 1):
        actual = ruta[i]
        siguiente = ruta[i + 1]

        if actual not in grafo or siguiente not in grafo[actual]:
            return False

        costo_calculado += grafo[actual][siguiente]

    return costo_calculado == distancia


def calcular_ruta_optima(origen, destino):
    """
    Calcula la ruta mas corta utilizando Dijkstra.
    Esta version es provisional para probar el agente
    mientras se integra la implementacion de Juan Camilo.
    """

    grafo = {
        "P": {"A": 350, "B": 520},
        "A": {"P": 350, "C": 400, "D": 600},
        "B": {"P": 520, "D": 220, "E": 500},
        "C": {"A": 400, "D": 250, "F": 450},
        "D": {"A": 600, "B": 220, "C": 250, "F": 180, "E": 300},
        "E": {"B": 500, "D": 300, "F": 250, "V": 350},
        "F": {"C": 450, "D": 180, "E": 250, "V": 390},
        "V": {"E": 350, "F": 390}
    }

    if origen not in grafo or destino not in grafo:
        return None, None

    distancias = {vertice: float("inf") for vertice in grafo}
    anteriores = {vertice: None for vertice in grafo}

    distancias[origen] = 0
    pendientes = list(grafo.keys())
    visitados = set()

    while pendientes:
        actual = min(
            (v for v in pendientes if v not in visitados),
            key=lambda v: distancias[v],
            default=None
        )

        if actual is None or distancias[actual] == float("inf"):
            break

        visitados.add(actual)

        if actual == destino:
            break

        for vecino, peso in grafo[actual].items():
            nueva_distancia = distancias[actual] + peso

            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                anteriores[vecino] = actual

    if distancias[destino] == float("inf"):
        return None, None

    ruta = []
    actual = destino

    while actual is not None:
        ruta.insert(0, actual)
        actual = anteriores[actual]

    return ruta, distancias[destino]


def main():
    print("===================================")
    print("   AGENTE IA - MINIPROYECTO 5")
    print("===================================")
    print("Especialidad: Algoritmo de Dijkstra")

    pregunta = input("\nEscribe una pregunta para el agente: ")

    respuesta = consultar_modelo(pregunta)

    print("\nRespuesta del agente:")
    print(respuesta)


if __name__ == "__main__":
    main()
