# Integración del agente de inteligencia artificial local

## 1. Objetivo

Integrar un agente de inteligencia artificial local al proyecto de optimización de rutas, utilizando los resultados calculados por el algoritmo de Dijkstra para generar explicaciones en lenguaje natural.

El propósito es complementar el funcionamiento del algoritmo mediante un modelo de inteligencia artificial que reciba la información calculada por Python y pueda explicarla al usuario, sin realizar por su cuenta el cálculo de la ruta óptima.

## 2. Introducción

Como parte del Miniproyecto 5 de Matemáticas Discretas II, se desarrolló e integró un agente de inteligencia artificial local utilizando Python, Ollama y el modelo Qwen2.5 de 0.5B Instruct.

El agente permite complementar el sistema de optimización de rutas mediante la generación de explicaciones en lenguaje natural sobre los resultados obtenidos por el algoritmo de Dijkstra.

Es importante aclarar que el cálculo de las rutas permanece bajo la responsabilidad del algoritmo de Dijkstra implementado en Python. El modelo de inteligencia artificial cumple una función complementaria de explicación y no reemplaza el cálculo matemático.

## 3. Herramientas y tecnologías utilizadas

Para el desarrollo de esta integración se utilizaron las siguientes herramientas:

| **Herramienta** | **Función** |
|---|---|
| Python 3.11.9 | Lenguaje utilizado para implementar la integración y ejecutar las pruebas. |
| Ollama | Plataforma utilizada para ejecutar el modelo de inteligencia artificial localmente. |
| Qwen2.5 0.5B Instruct | Modelo de lenguaje utilizado para generar explicaciones en lenguaje natural. |
| Biblioteca `requests` | Permite realizar solicitudes HTTP desde Python hacia la API local de Ollama. |
| Dijkstra | Algoritmo encargado de calcular las rutas más cortas en el grafo. |
| CSV | Formato utilizado para almacenar los resultados de las diez consultas. |

## 4. Metodología de desarrollo e integración

Para desarrollar e integrar el agente de inteligencia artificial local, inicialmente se verificó la instalación de Python y Ollama en el equipo. Posteriormente, se descargó mediante Ollama el modelo recomendado `qwen2.5:0.5b-instruct` y se instaló la biblioteca `requests`, necesaria para establecer la comunicación entre Python y el servicio local. Se trabajó con el modelo recomendado, por lo que no fue necesario utilizar una alternativa.

La conexión se realizó mediante la API de Ollama, utilizando el endpoint `http://localhost:11434/api/generate`.

Una vez configurado el entorno, se desarrolló el archivo `src/agente_ia.py`, encargado de conectar el programa de Python con el modelo de inteligencia artificial.

El proceso de funcionamiento es el siguiente:

1. El usuario proporciona un vértice de origen y uno de destino.
2. Python recibe estos datos y ejecuta el algoritmo de Dijkstra del grupo.
3. Se obtiene la ruta de menor costo y su distancia total.
4. Python realiza las validaciones implementadas sobre la ruta obtenida.
5. Los resultados calculados se envían al modelo local Qwen mediante una solicitud a la API de Ollama.
6. El agente genera una explicación en lenguaje natural a partir de la información proporcionada.
7. Se compara la ruta y la distancia mencionadas por el modelo con los resultados oficiales de Python.
8. Cuando el comentario generado por Qwen no coincide con la ruta o el costo oficial, el sistema lo descarta y conserva la explicación generada por Python.

De esta manera, el agente no calcula las rutas ni reemplaza el algoritmo de Dijkstra. Python mantiene la responsabilidad del cálculo y las validaciones, mientras que la inteligencia artificial se utiliza como apoyo para explicar los resultados.

Finalmente, se desarrolló el archivo `pruebas/consultas_agente.py`, mediante el cual se ejecutaron diez consultas para evaluar el funcionamiento de la integración. Las pruebas incluyeron diferentes combinaciones de nodos de origen y destino, así como modificaciones controladas en los pesos de algunas aristas.

Los resultados obtenidos se almacenaron en `resultados/consultas_agente.csv` para facilitar su revisión y análisis.

## 5. Pruebas realizadas

Se ejecutaron diez consultas para comprobar el funcionamiento de la integración entre Python, Dijkstra y el modelo Qwen.

Las pruebas incluyeron consultas sobre el grafo original y modificaciones controladas en los pesos de algunas aristas, con el propósito de observar cómo cambiaban las rutas calculadas.

### 5.1. Descripción de las consultas realizadas

| **N.º** | **Origen** | **Destino** | **Tipo de prueba** | **Ruta obtenida por Python** | **Distancia** |
|---|---|---|---|---|---|
| 1 | P | V | Grafo original | P → B → D → F → V | 1310 m |
| 2 | P | A | Grafo original | P → A | 350 m |
| 3 | A | V | Grafo original | A → D → F → V | 1170 m |
| 4 | B | V | Grafo original | B → D → F → V | 790 m |
| 5 | C | V | Grafo original | C → D → F → V | 820 m |
| 6 | D | P | Grafo original | D → B → P | 740 m |
| 7 | E | A | Grafo original | E → D → A | 900 m |
| 8 | P | V | Modificación del peso de P-B | P → A → D → F → V | 1520 m |
| 9 | P | V | Modificación del peso de D-F | P → B → E → V | 1370 m |
| 10 | A | F | Modificación del peso de C-F | A → C → F | 500 m |

En total, se realizaron siete consultas sobre el grafo original y tres consultas con modificaciones en los pesos de algunas aristas.

### 5.2. Registro de resultados

Los resultados de las diez consultas se almacenaron en el archivo `resultados/consultas_agente.csv`.

Este archivo registra información como:

- Número de consulta.
- Nodo de origen.
- Nodo de destino.
- Tipo de prueba realizada.
- Ruta calculada.
- Distancia en metros.
- Resultado de la validación.
- Estado de la respuesta de inteligencia artificial.
- Explicación obtenida.

El registro permite consultar y analizar el comportamiento del agente en cada una de las pruebas realizadas.

## 6. Resultados obtenidos

Los resultados generales de las diez consultas fueron los siguientes:

- Consultas ejecutadas: 10.
- Rutas que superaron las validaciones implementadas en Python: 10.
- Respuestas recibidas del modelo Qwen: 10.
- Coincidencias entre la ruta y el costo mencionados por Qwen y los resultados de Python: 5.
- Diferencias entre la ruta y el costo mencionados por Qwen y los resultados de Python: 5.

En las diez consultas, Python ejecutó el algoritmo de Dijkstra y las rutas obtenidas superaron las validaciones implementadas. Se comprobó la existencia de las conexiones, los nodos de origen y destino y la correspondencia entre la ruta y la suma de sus pesos.

Por otra parte, el modelo Qwen recibió los resultados calculados por Python y generó respuestas en lenguaje natural. Sin embargo, durante las pruebas se identificaron limitaciones en la precisión de sus explicaciones.

En cinco de las diez consultas, la ruta y el costo mencionados por el modelo coincidieron con los resultados de Python. En las otras cinco, se presentaron diferencias que llevaron al sistema a descartar el comentario generado por la IA y conservar la explicación oficial de Python.

De acuerdo con el criterio de coincidencia de ruta y costo establecido para las pruebas, se obtuvo una coincidencia del 50 %. Este porcentaje evalúa únicamente la correspondencia entre la ruta y el costo, y no garantiza que las explicaciones completas del modelo fueran semánticamente correctas.

## 7. Validación y limitaciones

La validación implementada en Python comprueba que los vértices de la ruta estén conectados mediante aristas existentes, que la ruta comience y termine en los nodos solicitados y que la suma de los pesos de las aristas recorridas corresponda con la distancia calculada.

Por otra parte, la comparación con la respuesta de Qwen permite identificar diferencias entre la ruta y el costo mencionados por el modelo y los resultados oficiales obtenidos por Python.

El modelo Qwen2.5 de 0.5B Instruct, seleccionado por ser el modelo pequeño recomendado para la ejecución local, permitió establecer la comunicación con Ollama y recibir respuestas a las consultas. Sin embargo, presentó dificultades para generar explicaciones técnicas completamente precisas.

El modelo puede generar explicaciones con información adicional imprecisa o que no corresponda completamente con los datos del grafo. Por esta razón, las respuestas se contrastan con los resultados oficiales calculados por Python.

Para evitar que estas imprecisiones afectaran los resultados matemáticos, el sistema conserva la explicación generada por Python cuando el comentario de la IA no coincide con la ruta o el costo oficial.

Es importante señalar que las validaciones descritas comprueban la estructura de la ruta y la correspondencia de su distancia, mientras que el cálculo de la ruta de menor costo corresponde a la ejecución del algoritmo de Dijkstra.

## 8. Discusión

Los resultados obtenidos permiten evidenciar que la integración de la inteligencia artificial local fue funcional desde el punto de vista de la comunicación entre Python y Ollama.

Sin embargo, la coincidencia del 50 % entre las rutas y los costos mencionados por Qwen y los resultados oficiales demuestra que el modelo presentó dificultades para interpretar y explicar correctamente la información recibida.

Esto permite reconocer que la incorporación de un modelo de inteligencia artificial no garantiza por sí sola la precisión de las respuestas. Por esta razón, fue importante mantener a Python como responsable de los cálculos y las validaciones, utilizando Qwen únicamente como apoyo para generar explicaciones en lenguaje natural.

Aunque el modelo presentó limitaciones, las pruebas permitieron comprobar el funcionamiento de la integración y reconocer la importancia de contrastar las respuestas de la inteligencia artificial con los resultados obtenidos mediante el algoritmo.

## 9. Conclusión

La integración de Ollama con Qwen2.5 de 0.5B permitió incorporar un componente de inteligencia artificial local al proyecto, capaz de recibir los resultados obtenidos mediante Dijkstra y generar respuestas en lenguaje natural.

Se cumplió con la configuración de Python y Ollama, la utilización del modelo recomendado, la conexión del agente con el programa principal y la ejecución de diez consultas de prueba con diferentes nodos y modificaciones controladas en los pesos de algunas aristas.

Las pruebas permitieron identificar las limitaciones del modelo y comprobar la importancia de mantener la validación matemática en Python, evitando que las respuestas imprecisas de la IA alteren los resultados del algoritmo.

En conclusión, la inteligencia artificial puede complementar el proyecto mediante explicaciones de los resultados, mientras que el cálculo y la validación de las rutas permanecen bajo la responsabilidad de Python.

## 10. Archivos relacionados

Los principales archivos utilizados en esta integración son:

| **Archivo** | **Descripción** |
|---|---|
| `src/agente_ia.py` | Implementación del agente de inteligencia artificial y su conexión con Ollama. |
| `pruebas/consultas_agente.py` | Ejecución de las diez consultas de prueba. |
| `resultados/consultas_agente.csv` | Registro de los resultados obtenidos en las pruebas. |
| `documentacion/agente_ia.md` | Documentación completa de la integración del agente. |

## 11. Ejecución de las pruebas

Para ejecutar las pruebas de integración, es necesario contar con Python 3.11.9, Ollama, el modelo `qwen2.5:0.5b-instruct` y la biblioteca `requests` instalados y configurados.

Con Ollama disponible y el modelo descargado, desde la carpeta principal del proyecto se ejecuta el siguiente comando:

```powershell
python -m pruebas.consultas_agente
```

Al finalizar, los resultados de las consultas se almacenan en `resultados/consultas_agente.csv`.