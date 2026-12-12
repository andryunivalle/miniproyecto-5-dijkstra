\# Guía de ejecución del proyecto



\## 1. Requisitos



Para ejecutar el agente de inteligencia artificial se necesita:



\- Python 3.11 o superior.

\- Ollama instalado.

\- Modelo local `qwen2.5:0.5b-instruct`.

\- Biblioteca Python `requests`.



\## 2. Instalación y configuración



\### 2.1. Verificar la instalación de Python



Ejecutar el siguiente comando:



```powershell

python --version

```



\### 2.2. Instalar la biblioteca necesaria



```powershell

python -m pip install requests

```



\### 2.3. Verificar que Ollama esté disponible



```powershell

ollama --version

```



\### 2.4. Descargar el modelo de inteligencia artificial



```powershell

ollama pull qwen2.5:0.5b-instruct

```



\## 3. Ejecución de las pruebas del agente IA



Desde la carpeta principal del proyecto, ejecutar:



```powershell

python -m pruebas.consultas\_agente

```



Este comando ejecuta diez consultas que utilizan el algoritmo de Dijkstra y el agente de inteligencia artificial local.



Las pruebas incluyen:



\- Consultas entre diferentes pares de vértices.

\- Consultas con el grafo original.

\- Escenarios con modificación de pesos de las aristas.

\- Validación de las rutas obtenidas.

\- Generación de explicaciones mediante el agente IA.



\## 4. Resultados



Al finalizar la ejecución se genera el archivo:



`resultados/consultas\_agente.csv`



Este archivo contiene el origen, destino, ruta calculada, distancia, validación y respuesta del agente IA para cada consulta.



\## 5. Consideraciones



\- Dijkstra es el encargado de calcular la ruta de menor costo.

\- El agente IA recibe los resultados calculados por Python y genera explicaciones.

\- La respuesta de la IA no reemplaza el cálculo ni la validación del algoritmo.

\- La validación comprueba que la ruta exista y que la suma de sus pesos coincida con la distancia calculada.

\- Las respuestas generadas por el modelo pueden contener información imprecisa, por lo que deben contrastarse con los resultados oficiales de Python.

