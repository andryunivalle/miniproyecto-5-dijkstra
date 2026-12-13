\# Informe del agente de inteligencia artificial local



\## 1. Introducción



Como parte del Miniproyecto 5 de Matemáticas Discretas II, se desarrolló e integró un agente de inteligencia artificial local con el propósito de complementar el funcionamiento del algoritmo de Dijkstra mediante la generación de explicaciones en lenguaje natural.



Para esta integración se utilizaron Python, Ollama y el modelo Qwen2.5 de 0.5B Instruct. El agente recibe los resultados calculados por Python y los utiliza como información de entrada para generar una explicación sobre la ruta más corta encontrada.



Es importante aclarar que el cálculo de las rutas permanece bajo la responsabilidad del algoritmo de Dijkstra implementado en Python. El modelo de inteligencia artificial cumple una función complementaria de explicación y no reemplaza el cálculo matemático.



\## 2. Herramientas y tecnologías utilizadas



Para el desarrollo de esta parte del proyecto se utilizaron las siguientes herramientas:



| Herramienta | Función |

| --- | --- |

| Python 3.11.9 | Lenguaje utilizado para implementar la integración y ejecutar las pruebas. |

| Ollama | Plataforma utilizada para ejecutar el modelo de inteligencia artificial localmente. |

| Qwen2.5 0.5B Instruct | Modelo de lenguaje utilizado para generar explicaciones en lenguaje natural. |

| Biblioteca requests | Permite realizar solicitudes HTTP desde Python hacia la API local de Ollama. |

| Dijkstra | Algoritmo encargado de calcular las rutas más cortas en el grafo. |

| CSV | Formato utilizado para almacenar los resultados de las diez consultas. |



\## 3. Metodología de desarrollo e integración



Para desarrollar e integrar el agente de inteligencia artificial local, inicialmente se verificó la instalación de Python y Ollama en el equipo. Posteriormente, se descargó mediante Ollama el modelo `qwen2.5:0.5b-instruct` y se instaló la biblioteca `requests`, necesaria para establecer la comunicación entre Python y el servicio local. La conexión se realizó mediante la API de Ollama, utilizando el endpoint `http://localhost:11434/api/generate`.



Una vez configurado el entorno, se desarrolló el archivo `src/agente\_ia.py`, encargado de conectar el programa de Python con el modelo de inteligencia artificial. El funcionamiento comienza cuando el usuario proporciona los nodos de origen y destino. Python recibe estos datos y ejecuta el algoritmo de Dijkstra para calcular la ruta más corta y su distancia correspondiente. Después, el sistema realiza las validaciones implementadas para comprobar la información obtenida y envía los resultados al modelo Qwen mediante una solicitud a la API local de Ollama, con el propósito de generar una explicación en lenguaje natural.



Posteriormente, se compara la ruta y la distancia mencionadas por el modelo con los resultados oficiales calculados por Python. Cuando el comentario generado por Qwen no coincide con la ruta o el costo oficial, el sistema lo descarta y conserva la explicación generada por Python. De esta manera, la inteligencia artificial cumple una función complementaria, mientras que Python mantiene la responsabilidad del cálculo y la validación matemática.



Finalmente, se desarrolló el archivo `pruebas/consultas\_agente.py`, mediante el cual se ejecutaron diez consultas para evaluar el funcionamiento de la integración. Las pruebas incluyeron diferentes combinaciones de nodos de origen y destino, así como modificaciones controladas en los pesos de algunas aristas. En cada consulta se verificó la existencia de las conexiones, que la ruta comenzara y terminara en los nodos solicitados y que la suma de los pesos de las aristas recorridas correspondiera con la distancia calculada. Los resultados obtenidos se almacenaron en el archivo `resultados/consultas\_agente.csv` para facilitar su revisión y análisis.



\## 4. Pruebas integrales del agente de inteligencia artificial



Para evaluar el funcionamiento de la integración se desarrolló el archivo `pruebas/consultas\_agente.py`, mediante el cual se ejecutaron diez consultas utilizando diferentes nodos de origen y destino.



Las pruebas incluyeron consultas sobre el grafo original y modificaciones controladas en los pesos de algunas aristas, con el propósito de observar cómo cambiaban las rutas calculadas.



\### 4.1. Descripción de las consultas realizadas



| Consulta | Origen | Destino | Tipo de prueba | Ruta calculada por Python | Distancia |

| --- | --- | --- | --- | --- | --- |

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



\### 4.2. Registro de resultados



Los resultados de las diez consultas se almacenaron en el archivo:



`resultados/consultas\_agente.csv`



Este archivo registra información como:



\- Número de consulta.

\- Nodo de origen.

\- Nodo de destino.

\- Tipo de prueba realizada.

\- Ruta calculada.

\- Distancia en metros.

\- Resultado de la validación.

\- Estado de la respuesta de inteligencia artificial.

\- Explicación obtenida.



El registro permite consultar y analizar el comportamiento del agente en cada una de las pruebas realizadas.



\## 5. Resultados y análisis de las pruebas del agente de inteligencia artificial



Se realizaron diez consultas para evaluar el funcionamiento del agente de inteligencia artificial integrado con Python y Ollama, utilizando el modelo local Qwen2.5 de 0.5B Instruct. Las pruebas incluyeron diferentes combinaciones de nodos de origen y destino, así como modificaciones controladas en los pesos de algunas aristas para comprobar el comportamiento del sistema ante cambios en el grafo.



En las diez consultas, Python ejecutó el algoritmo de Dijkstra y las rutas obtenidas superaron las validaciones implementadas, comprobando la existencia de las conexiones, los nodos de origen y destino y la correspondencia entre la ruta y la suma de sus pesos.



Por otra parte, el modelo Qwen recibió los resultados calculados por Python y generó respuestas en lenguaje natural. Sin embargo, durante las pruebas se identificaron limitaciones en la precisión de sus explicaciones. En cinco de las diez consultas, la ruta y el costo mencionados por el modelo coincidieron con los resultados de Python; en las otras cinco, se presentaron diferencias que llevaron al sistema a descartar el comentario generado por la IA y conservar la explicación oficial de Python.



De acuerdo con el criterio de coincidencia de ruta y costo establecido en la guía del proyecto, se obtuvo una coincidencia inicial del 50 %. Este porcentaje evalúa únicamente la correspondencia entre la ruta y el costo, y no garantiza que las explicaciones completas del modelo fueran semánticamente correctas.



\## 6. Limitaciones identificadas



Las imprecisiones observadas pueden relacionarse con las limitaciones del modelo Qwen2.5 de 0.5B Instruct, seleccionado por ser el modelo pequeño recomendado para la ejecución local. Aunque permitió establecer la comunicación entre Python y Ollama y recibir respuestas a las consultas, presentó dificultades para generar explicaciones técnicas completamente precisas.



Para evitar que estas imprecisiones afectaran los resultados matemáticos, el sistema conserva los resultados calculados por Python cuando la respuesta del modelo no coincide con la ruta o el costo oficial. De esta manera, la inteligencia artificial cumple una función complementaria de explicación, mientras que el cálculo y la validación de las rutas permanecen bajo la responsabilidad de Python.



Los resultados evidencian que la integración del agente local es funcional, aunque su capacidad de explicación presenta oportunidades de mejora. Se reconoce que la precisión del modelo utilizado fue limitada y que sus respuestas deben contrastarse con los resultados del algoritmo.



\## 7. Discusión



Los resultados obtenidos permiten evidenciar que la integración de la inteligencia artificial local fue funcional desde el punto de vista de la comunicación entre Python y Ollama. Sin embargo, la coincidencia del 50 % entre las rutas y los costos generados por Qwen y los resultados oficiales demuestra que el modelo presentó dificultades para interpretar y explicar correctamente la información recibida.



Esto permite reconocer que la incorporación de un modelo de inteligencia artificial no garantiza por sí sola la precisión de las respuestas. Por esta razón, fue importante mantener a Python como responsable de los cálculos y las validaciones, utilizando Qwen únicamente como apoyo para generar explicaciones en lenguaje natural.



Aunque el modelo presentó limitaciones, las pruebas permitieron comprobar el funcionamiento de la integración y reconocer la importancia de contrastar las respuestas de la inteligencia artificial con los resultados obtenidos mediante el algoritmo.



\## 8. Conclusión del agente de inteligencia artificial



La integración de Ollama con Qwen2.5 de 0.5B permitió incorporar un componente de inteligencia artificial local al proyecto, capaz de recibir los resultados obtenidos mediante Dijkstra y generar respuestas en lenguaje natural. Las pruebas también permitieron identificar las limitaciones del modelo y comprobar la importancia de mantener la validación matemática en Python, evitando que las respuestas imprecisas de la IA alteren los resultados del algoritmo.



En conclusión, se cumplió con la implementación del agente local, la comunicación con el modelo recomendado y la ejecución de diez consultas de prueba. La experiencia permitió reconocer tanto las posibilidades de utilizar inteligencia artificial local en un proyecto de optimización de rutas como la importancia de mantener mecanismos de verificación que garanticen la confiabilidad de los resultados.







