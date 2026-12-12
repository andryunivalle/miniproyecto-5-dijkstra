
import requests

# Importar el grafo y el algoritmo implementados por Juan
from src.grafo import ARISTAS, construir_grafo
from src.dijkstra import dijkstra_heap


# Configuracion del modelo de inteligencia artificial
MODELO = "qwen2.5:0.5b-instruct"
URL_OLLAMA = "http://localhost:11434/api/generate"


# Construir el grafo original del proyecto
GRAFO = construir_grafo(ARISTAS)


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
5. No modificar los resultados recibidos desde Python.
6. No calcular rutas por tu cuenta.
7. Si no tienes los datos necesarios, debes indicarlo.
8. Responder siempre en espanol.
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

    ruta_texto = " -> ".join(ruta)

    # Esta es la explicacion oficial generada por Python.
    explicacion_python = (
        f"La ruta mas corta desde {origen} hasta {destino} "
        f"es {ruta_texto}. "
        f"El recorrido comienza en {origen}, "
        f"continua por los vertices intermedios "
        f"y termina en {destino}. "
        f"La distancia total calculada por Dijkstra "
        f"es de {distancia} metros."
    )

    prompt = f"""
Eres un asistente que explica resultados de Dijkstra.

Explica solamente los siguientes datos:

Origen: {origen}
Destino: {destino}
Ruta exacta: {ruta_texto}
Distancia total: {distancia} metros.

Reglas:
- Repite exactamente el origen y el destino.
- Conserva la ruta y la distancia indicadas.
- No agregues otros vertices.
- No inventes distancias parciales.
- No cambies los datos.
- Si no puedes explicar estos datos, dilo.
- Responde en español en dos oraciones.
"""

    respuesta_ia = consultar_modelo(prompt)

    # Comprobar que Qwen mencione la ruta y la distancia.
    ruta_comprobacion = ruta_texto.lower().replace(" ", "")
    respuesta_comprobacion = respuesta_ia.lower().replace(" ", "")

    ruta_coincide = ruta_comprobacion in respuesta_comprobacion
    distancia_coincide = (
        str(distancia) in respuesta_ia
        and "metro" in respuesta_ia.lower()
    )

    if respuesta_ia.startswith("Error:") or respuesta_ia.startswith("Error al consultar"):
        comentario = respuesta_ia

    elif ruta_coincide and distancia_coincide:
        comentario = (
            "Comentario de Qwen (coinciden ruta y distancia; "
            "contenido no verificado semanticamente):\n"
            + respuesta_ia
        )

    else:
        comentario = (
            "Comentario de Qwen descartado: no coincide "
            "con la ruta o distancia oficial."
        )

    return (
        "Explicacion oficial generada por Python:\n"
        + explicacion_python
        + "\n\n"
        + comentario
    )

def validar_resultado(origen, destino, ruta, distancia, grafo=GRAFO):
    """
    Comprueba que la ruta sea valida para el grafo recibido
    y que la suma de sus pesos coincida con la distancia.
    """

    if not ruta:
        return False

    if ruta[0] != origen or ruta[-1] != destino:
        return False

    costo_calculado = 0

    for i in range(len(ruta) - 1):
        actual = ruta[i]
        siguiente = ruta[i + 1]

        vecinos = dict(grafo.get(actual, []))

        if siguiente not in vecinos:
            return False

        costo_calculado += vecinos[siguiente]

    return costo_calculado == distancia

def calcular_ruta_optima(origen, destino, grafo=GRAFO):
    """
    Utiliza la implementacion de Dijkstra con heap
    desarrollada por Juan Camilo.
    """

    resultado = dijkstra_heap(grafo, origen, destino)

    return resultado["ruta"], resultado["costo"]


def main():
    print("===================================")
    print("   AGENTE IA - MINIPROYECTO 5")
    print("===================================")
    print("Especialidad: Algoritmo de Dijkstra")

    origen = input("\nEscribe el nodo de origen: ").strip().upper()
    destino = input("Escribe el nodo de destino: ").strip().upper()

    try:
        ruta, distancia = calcular_ruta_optima(origen, destino)

        if ruta is None:
            print("\nNo existe una ruta entre esos nodos.")
            return

        print("\nResultado calculado por Python:")
        print("Ruta:", " -> ".join(ruta))
        print("Distancia:", distancia, "metros")

        if not validar_resultado(origen, destino, ruta, distancia):
            print("\nError: la validacion de la ruta fallo.")
            return

        print("\nValidacion: correcta.")

        print("\nExplicacion del agente IA:")
        respuesta = explicar_resultado(
            origen,
            destino,
            ruta,
            distancia
        )

        print(respuesta)

    except ValueError as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()
