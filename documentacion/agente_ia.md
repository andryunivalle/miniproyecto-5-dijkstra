\# Integración del agente de inteligencia artificial



\## Objetivo



Integrar un agente de inteligencia artificial local al proyecto de optimización de rutas, utilizando los resultados calculados por el algoritmo de Dijkstra para generar explicaciones en lenguaje natural.



\## Herramientas utilizadas



\- Python 3.11.9.

\- Ollama para ejecutar modelos de inteligencia artificial localmente.

\- Modelo `qwen2.5:0.5b-instruct`.

\- Biblioteca `requests` para realizar las solicitudes al servicio local de Ollama.



\## Funcionamiento



La integración se desarrolla en el archivo `src/agente\_ia.py`.



El proceso funciona de la siguiente manera:



1\. El usuario proporciona un vértice de origen y uno de destino.

2\. Python ejecuta el algoritmo de Dijkstra para calcular la ruta de menor costo.

3\. Se obtiene la ruta y su distancia total.

4\. Se valida que la ruta exista en el grafo y que la suma de sus pesos coincida con la distancia calculada.

5\. Los resultados se envían al modelo local Qwen mediante Ollama.

6\. El agente genera una explicación en lenguaje natural a partir de los datos proporcionados.



El agente no calcula las rutas. Esta responsabilidad pertenece al algoritmo de Dijkstra implementado en Python.



\## Pruebas realizadas



Se ejecutaron diez consultas para comprobar el funcionamiento de la integración.



| N.º | Origen | Destino | Tipo de prueba | Ruta obtenida | Distancia |

|---|---|---|---|---|---:|

| 1 | P | V | Grafo original | P-B-D-F-V | 1310 m |

| 2 | P | A | Grafo original | P-A | 350 m |

| 3 | A | V | Grafo original | A-D-F-V | 1170 m |

| 4 | B | V | Grafo original | B-D-F-V | 790 m |

| 5 | C | V | Grafo original | C-D-F-V | 820 m |

| 6 | D | P | Grafo original | D-B-P | 740 m |

| 7 | E | A | Grafo original | E-D-A | 900 m |

| 8 | P | V | Modificación de peso P-B | P-A-D-F-V | 1520 m |

| 9 | P | V | Modificación de peso D-F | P-B-E-V | 1370 m |

| 10 | A | F | Modificación de peso C-F | A-C-F | 500 m |



\## Resultados obtenidos



\- Consultas ejecutadas: 10.

\- Rutas validadas correctamente: 10.

\- Respuestas recibidas del modelo Qwen: 10.



Todas las rutas pasaron las comprobaciones de existencia de aristas y correspondencia entre la suma de sus pesos y la distancia calculada.



Los resultados de las consultas se almacenan en `resultados/consultas\_agente.csv`.



\## Validación y limitaciones



La validación de Python comprueba que los vértices de la ruta estén conectados mediante aristas existentes y que la suma de los pesos corresponda a la distancia obtenida.



El modelo Qwen puede generar explicaciones con información adicional imprecisa o que no corresponda completamente con los datos del grafo. Por esta razón, la explicación oficial se construye a partir de los resultados calculados por Python.



La comprobación de coincidencia entre la ruta y la distancia en la respuesta de Qwen no garantiza que todo el contenido generado sea semánticamente correcto.



\## Conclusión



La integración permitió conectar el algoritmo de Dijkstra con un modelo de inteligencia artificial ejecutado localmente mediante Ollama. Las diez consultas realizadas produjeron rutas que superaron las validaciones implementadas.



Se comprobó que la inteligencia artificial puede complementar el proyecto explicando los resultados, mientras que el cálculo y la validación de las rutas permanecen bajo el control de Python.

