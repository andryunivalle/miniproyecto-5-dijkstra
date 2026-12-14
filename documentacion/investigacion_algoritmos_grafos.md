# 1. EXPLICACIÓN CONCEPTUAL DE OTROS ALGORITMOS DE GRAFOS

## 1.1. Búsqueda en anchura (BFS)

BFS (Breadth-First Search) es un algoritmo que permite recorrer un grafo explorando primero los vértices vecinos del punto de partida y posteriormente los vértices que se encuentran a mayor distancia en número de aristas.

Su funcionamiento utiliza una estructura de datos llamada cola (FIFO), donde el primer vértice que ingresa es el primero que se procesa.

Funcionamiento:

- Se selecciona un vértice inicial.

- Se marca como visitado y se introduce en una cola.

- Se extrae el primer vértice de la cola.

- Se visitan sus vecinos que todavía no han sido explorados.

- Se repite el procedimiento hasta que no queden vértices por recorrer.

Aplicación: permite recorrer grafos y encontrar caminos con el menor número de aristas cuando todas las conexiones tienen el mismo costo.

En conclusion BFS explora los nodos capa por capa (o nivel por nivel) usando una cola, lo que garantiza encontrar el camino más corto en grafos donde todas las conexiones tienen el mismo peso

### Ejemplo:

![Ejemplo Grafo BFS](../imagenes/Ejemplo_grafo_BFS.png)

Cómo funciona el ejemplo paso a paso:

Imagina que buscas qué tan lejos estás de conocer a Elena en Facebook:

1. Nivel 0 (Nodo inicial): Empiezas en tu propio perfil (Tú) y lo agregas a una fila (cola) de revisión.

2. Nivel 1 (Vecinos directos): Revisas a tus contactos directos: Ana, Luis y Carlos. Ninguno es Elena, así que los marcas como visitados y agregas a sus contactos a la cola.

3. Nivel 2 (Amigos de amigos): Siguiendo el orden de llegada, revisas primero los contactos de Ana (Sofía, Mateo) y luego los de Luis, donde finalmente encuentras a Elena.

- Encuentra el camino más corto: Al revisar primero a todos los contactos de 1.er grado antes de pasar a los de 2.º grado, te asegura que no exista una conexión más directa.

- Evita ciclos infinitos: Si Luis y Ana también son amigos entre sí, BFS recuerda que ya fueron visitados y no vuelve a revisarlos.

- Uso de cola (FIFO): Funciona exactamente como una fila en un banco: el primer amigo que descubres es el primero cuyos contactos vas a explorar.

## 1.2. Búsqueda en profundidad (DFS)

DFS (Depth-First Search) es un algoritmo de recorrido que explora un camino del grafo hasta donde sea posible antes de regresar y explorar otras alternativas.

Utiliza una estructura de datos llamada pila (LIFO) o puede implementarse mediante recursividad.

Funcionamiento:

- Se selecciona un vértice inicial.

- Se marca como visitado.

- Se selecciona un vecino que todavía no haya sido visitado.

- Se continúa explorando en profundidad.

- Cuando no existen vecinos disponibles, se regresa al vértice anterior y se continúa con otras conexiones.

Aplicación: se utiliza para recorrer grafos, detectar componentes conexas, identificar ciclos y explorar estructuras de datos.

### Ejemplo:
![Ejemplo Grafo DFS](../imagenes/Ejemplo_grafo_DFS.png)


## 1.3. Algoritmo de Kruskal

Kruskal es un algoritmo utilizado para encontrar un árbol de expansión mínima en un grafo no dirigido, conexo y ponderado.

Su objetivo es conectar todos los vértices utilizando el menor peso total posible, sin formar ciclos.

Funcionamiento:

- Se ordenan todas las aristas de menor a mayor peso.

- Se selecciona la arista de menor peso.

- Se verifica que agregarla no forme un ciclo.

- Si no forma un ciclo, se incorpora al árbol de expansión.

- Se repite el procedimiento hasta conectar todos los vértices.

Aplicación: permite diseñar redes de conexión de costo mínimo, como redes de carreteras, cableado y telecomunicaciones.

### Ejemplo:
![Ejemplo Grafo Kruskal](../imagenes/Ejemplo_grafo_Kruskal.png)

## 1.4. Algoritmo de Prim

Prim es un algoritmo que permite encontrar un árbol de expansión mínima en un grafo no dirigido, conexo y ponderado.

A diferencia de Kruskal, Prim comienza desde un vértice inicial y va construyendo progresivamente un árbol, agregando la arista de menor peso que conecte un vértice ya incluido con otro que todavía no pertenezca al árbol.

Funcionamiento:

- Se selecciona un vértice inicial.

- Se consideran las aristas que salen de los vértices incluidos en el árbol.

- Se selecciona la arista de menor peso que conecte con un vértice nuevo.

- Se incorpora el nuevo vértice.

- Se repite hasta incluir todos los vértices.

Aplicación: se utiliza para construir redes de conexión con el menor costo total posible.

### Ejemplo:
![Ejemplo Grafo Prim](../imagenes/Ejemplo_grafo_Prim.png)

## 1.5. Algoritmo de Fleury

Fleury es un algoritmo que permite encontrar un recorrido euleriano en un grafo, es decir, un recorrido que atraviesa cada arista exactamente una vez.

Funcionamiento:

- Se determina si el grafo tiene un recorrido euleriano.

- Se selecciona un vértice inicial adecuado.

- Se elige una arista disponible que no sea un puente, siempre que exista otra alternativa.

- Se recorre la arista y se elimina del conjunto de aristas disponibles.

- Se continúa hasta recorrer todas las aristas.

Aplicación: permite resolver problemas donde se necesita recorrer todas las conexiones sin repetir ninguna, como ciertos problemas de inspección de rutas.

### Ejemplo:
![Ejemplo Grafo Fleury](../imagenes/Ejemplo_grafo_Fleury.png)

## 1.6. Algoritmo de Flujo Máximo

El problema de flujo máximo busca determinar la mayor cantidad de flujo que puede transportarse desde un vértice de origen hasta un vértice de destino en una red.

Cada conexión tiene una capacidad máxima que limita la cantidad de flujo que puede circular.

Uno de los algoritmos utilizados para resolver este problema es Ford-Fulkerson.

Funcionamiento general:

- Se establece un flujo inicial igual a cero.

- Se busca un camino desde el origen hasta el destino que tenga capacidad residual disponible.

- Se determina cuánto flujo adicional puede enviarse por ese camino.

- Se actualizan las capacidades residuales.

- Se repite hasta que no existan caminos disponibles para aumentar el flujo.

Aplicación: se utiliza en redes de transporte, distribución de recursos, telecomunicaciones y sistemas de suministro.

### Ejemplo:
Un ejemplo clásico del Algoritmo de Flujo Máximo (Ford-Fulkerson) permite enviar un flujo máximo de 23 unidades desde una fuente hasta un sumidero a través de una red de tuberías con capacidades limitadas.

![Ejemplo Grafo Flujo Maximo](../imagenes/Ejemplo_grafo_Flujo_Maximo.png)


1. Definición de la red

El grafo consta de 6 nodos y aristas dirigidas con una capacidad máxima (representada en el diagrama):
- Origen (S): Fuente donde se genera el flujo.
- Nodos intermedios (A, B, C, D): Estaciones de paso o distribución.
- Destino (T): Sumidero donde llega el flujo final.


2. Paso a paso para hallar el Flujo Máximo

Para resolverlo (usando búsqueda de caminos de aumento como Ford-Fulkerson o Edmonds-Karp), buscamos rutas desde S hasta T que aún tengan capacidad disponible y enviamos el máximo permitido por el "cuello de botella" de cada ruta:
1. Primera ruta (S -> A -> C -> T):
	- Capacidades disponibles: 16, 12 y 20.
	- Cuello de botella: 12 unidades.
	- Flujo acumulado: 12.
2. Segunda ruta (S -> B -> D ->T):
	- Capacidades disponibles: 13, 14 y 4.
	- Cuello de botella: 4 unidades (la arista D -> T) queda saturada.
	- Flujo acumulado: 12 + 4 = 16.
3. Tercera ruta (S -> B -> D -> C -> T):
	- Capacidades restantes: (S -> B) tiene 9 (13 - 4), (B -> D) tiene 10 (14 - 4), (D -> C) tiene (7), y (C -> T) tiene 8 (20 - 12).
	- Cuello de botella: 7 unidades (la arista D -> C) queda saturada.
	- Flujo acumulado: 16 + 7 = 23.
4. Verificación final:
	- Aunque en (S -> A) quedan 4 unidades libres y en (S -> B) quedan (2), los nodos A y B ya no tienen rutas con capacidad disponible hacia C o T para evacuar más flujo.
	- Flujo Máximo Total = 23 unidades.


## 1.7. Diferencias entre los algoritmos

Aunque todos trabajan con grafos, sus objetivos son diferentes:

| Algoritmo | Objetivo principal |
| --- | --- |
| BFS | Recorrer un grafo por niveles. |
| DFS | Recorrer un grafo en profundidad. |
| Kruskal | Encontrar un árbol de expansión mínima. |
| Prim | Construir un árbol de expansión mínima. |
| Fleury | Encontrar un recorrido euleriano. |
| Flujo Máximo | Encontrar la mayor cantidad de flujo posible entre dos vértices. |
| Dijkstra | Encontrar caminos de distancia mínima desde un origen. |

Nota: Kruskal y Prim buscan conectar todos los vértices con el menor peso total, mientras que Dijkstra busca encontrar las distancias mínimas desde un origen. Son problemas diferentes.
