
import csv

from src.grafo import ARISTAS, construir_grafo
from src.agente_ia import (
    calcular_ruta_optima,
    validar_resultado,
    explicar_resultado
)


# Actualiza el peso de una arista en una copia del grafo.
def modificar_peso(aristas, nodo1, nodo2, nuevo_peso):
    nuevas_aristas = []

    for u, v, peso in aristas:
        if (u == nodo1 and v == nodo2) or (u == nodo2 and v == nodo1):
            nuevas_aristas.append((u, v, nuevo_peso))
        else:
            nuevas_aristas.append((u, v, peso))

    return nuevas_aristas


# Preparar los diez casos de prueba.
def crear_consultas():

    consultas = []

    # Primeros siete casos: grafo original.
    casos_originales = [
        ("P", "V"),
        ("P", "A"),
        ("A", "V"),
        ("B", "V"),
        ("C", "V"),
        ("D", "P"),
        ("E", "A")
    ]

    for origen, destino in casos_originales:
        consultas.append({
            "origen": origen,
            "destino": destino,
            "descripcion": "Grafo original",
            "aristas": list(ARISTAS)
        })

    # Caso 8: aumentar el peso de P-B.
    aristas_8 = modificar_peso(ARISTAS, "P", "B", 900)

    consultas.append({
        "origen": "P",
        "destino": "V",
        "descripcion": "P-B aumenta de 520 a 900",
        "aristas": aristas_8
    })

    # Caso 9: aumentar el peso de D-F.
    aristas_9 = modificar_peso(ARISTAS, "D", "F", 700)

    consultas.append({
        "origen": "P",
        "destino": "V",
        "descripcion": "D-F aumenta de 180 a 700",
        "aristas": aristas_9
    })

    # Caso 10: disminuir el peso de C-F.
    aristas_10 = modificar_peso(ARISTAS, "C", "F", 100)

    consultas.append({
        "origen": "A",
        "destino": "F",
        "descripcion": "C-F disminuye de 450 a 100",
        "aristas": aristas_10
    })

    return consultas


def ejecutar_pruebas():

    consultas = crear_consultas()
    resultados = []

    print("======================================")
    print(" PRUEBAS DEL AGENTE IA - DIJKSTRA")
    print("======================================")

    for numero, consulta in enumerate(consultas, start=1):

        origen = consulta["origen"]
        destino = consulta["destino"]
        descripcion = consulta["descripcion"]

        # Construir el grafo correspondiente a esta prueba.
        grafo = construir_grafo(consulta["aristas"])

        # Calcular la ruta utilizando el Dijkstra de Juan.
        ruta, distancia = calcular_ruta_optima(
            origen,
            destino,
            grafo
        )

        # Validar la ruta y su distancia.
        validacion = validar_resultado(
            origen,
            destino,
            ruta,
            distancia,
            grafo
        )

        if ruta is None:
            ruta_texto = "No existe ruta"
            explicacion = "No se encontro una ruta."
            estado_ia = "No aplica"

        else:
            ruta_texto = " -> ".join(ruta)

            # Solicitar a Qwen la explicacion del resultado.
            explicacion = explicar_resultado(
                origen,
                destino,
                ruta,
                distancia
            )

            if "Error: El modelo tardo demasiado en responder." in explicacion:
                estado_ia = "Tiempo de espera agotado"

            elif "Error: No se pudo conectar con Ollama." in explicacion:
                estado_ia = "Error de conexion"

            elif "Error al consultar Ollama:" in explicacion:
                estado_ia = "Error de consulta"

            else:
                estado_ia = "Respuesta recibida"

        # Mostrar el resultado de la consulta.
        print(f"\nCONSULTA {numero}")
        print("Origen:", origen)
        print("Destino:", destino)
        print("Tipo:", descripcion)
        print("Ruta:", ruta_texto)
        print("Distancia:", distancia, "metros")
        print("Validacion:", "Correcta" if validacion else "Incorrecta")
        print("Estado de Qwen:", estado_ia)

        # Guardar los resultados.
        resultados.append({
            "consulta": numero,
            "origen": origen,
            "destino": destino,
            "tipo_prueba": descripcion,
            "ruta": ruta_texto,
            "distancia_metros": distancia,
            "validacion": validacion,
            "estado_ia": estado_ia,
            "explicacion": explicacion
        })

    # Exportar los resultados a un archivo CSV.
    with open(
        "resultados/consultas_agente.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as archivo:

        campos = [
            "consulta",
            "origen",
            "destino",
            "tipo_prueba",
            "ruta",
            "distancia_metros",
            "validacion",
            "estado_ia",
            "explicacion"
        ]

        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(resultados)

    print("\n======================================")
    print("RESUMEN DE LAS PRUEBAS")
    print("======================================")

    correctas = sum(
        1 for resultado in resultados
        if resultado["validacion"]
    )

    respuestas_ia = sum(
        1 for resultado in resultados
        if resultado["estado_ia"] == "Respuesta recibida"
    )

    print("Consultas ejecutadas:", len(resultados))
    print("Rutas validadas:", correctas)
    print("Respuestas recibidas de Qwen:", respuestas_ia)
    print("Archivo guardado: resultados/consultas_agente.csv")


if __name__ == "__main__":
    ejecutar_pruebas()
