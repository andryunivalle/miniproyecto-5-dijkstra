# DESARROLLO MANUAL DEL ALGORITMO DIJKSTRA:

# 1. INTRODUCCIÓN

El presente documento tiene como propósito desarrollar manualmente el algoritmo de Dijkstra, aplicado a un problema de optimización de rutas entre dos sedes universitarias: Príncipe, identificada con el vértice P, y Villa Campestre, identificada con el vértice V.

Para representar esta situación, se construye un grafo no dirigido y ponderado, en el que los vértices representan puntos de conexión y las aristas representan rutas con distancias asignadas. 

A partir de este modelo, se realiza la aplicación paso a paso del algoritmo de Dijkstra, mostrando paso a paso la selección de vértices, la actualización de distancias y la identificación de la ruta óptima.

Finalmente, se reconstruye el recorrido óptimo desde el punto de origen hasta el destino y se calcula su distancia total, permitiendo identificar la alternativa de desplazamiento más corta dentro del grafo planteado.


# **2. REPRESENTACIÓN DEL GRAFO**

### *2.1. Descripción general*

El problema se representa mediante un grafo no dirigido y ponderado, definido como:

G = (V,E)

Donde:

- **V**** **representa el conjunto de vértices.

- **E** representa el conjunto de aristas que conectan los vértices.

El grafo representa una red de rutas entre las sedes Príncipe y Villa Campestre. Los pesos de las aristas corresponden a distancias simuladas expresadas en metros.

### *2.2. Conjunto de vértices*

El conjunto de vértices está formado por ocho elementos:

V = { P,A,B,C,D,E,F,V }

Donde **P** representa el punto de origen (Príncipe), **V** representa el destino (Villa Campestre) y **A, B, C, D, E** y F representan puntos intermedios.

### *2.3. Conjunto de aristas*

Las conexiones del grafo son las siguientes:

E= {(P,A),(P,B),(A,C),(A,D),(B,D),(B,E),(C,D),(C,F),(D,F),(D,E),(E,F),(E,V),(F,V)}

![Grafo original](../imagenes/Grafo_original.png)

### *2.4. Tabla de conexiones y pesos*

| Arista | Peso (metros) |
| --- | --- |
| P – A | 350 |
| P – B | 520 |
| A – C | 400 |
| A – D | 600 |
| B – D | 220 |
| B – E | 500 |
| C – D | 250 |
| C – F | 450 |
| D – F | 180 |
| D – E | 300 |
| E – F | 250 |
| E – V | 350 |
| F – V | 390 |

![Grafo ponderado](../imagenes/Grafo_Ponderado.png)

### *2.5. Características del grafo*

- No dirigido: las conexiones pueden recorrerse en ambos sentidos.

- Ponderado: cada arista tiene un peso que representa una distancia.

- Conexo: existe al menos un camino entre cualquier par de vértices.

- Pesos positivos: todas las distancias son mayores que cero.

# 3. DESARROLLO MANUAL DEL ALGORITMO DE DIJKSTRA

### 3.1. Objetivo

Aplicar el algoritmo de Dijkstra para encontrar la ruta de menor distancia desde el vértice P (Príncipe) hasta el vértice V (Villa Campestre), utilizando los pesos establecidos en el grafo.

### 3.2. Inicialización

Se establece P como vértice de origen. La distancia inicial de P es cero, mientras que las distancias de los demás vértices se inicializan en infinito (∞), debido a que todavía no se conoce un camino desde el origen hacia ellos.

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | ∞ | — |
| B | ∞ | — |
| C | ∞ | — |
| D | ∞ | — |
| E | ∞ | — |
| F | ∞ | — |
| V | ∞ | — |

## 3.3. Iteraciones:

### 3.3.1. ***Primera iteración: ******selección del vértice P******:***

Se selecciona P porque tiene la menor distancia provisional, que es 0.

Se revisan sus dos vecinos:

Actualización de A:

A = 0+350 = 350

Como 350 es menor que infinito, se actualiza la distancia de A a 350 y su predecesor será P.

Actualización de B:

B = 0+520 = 520

Como 520 es menor que infinito, se actualiza la distancia de B a 520 y su predecesor será P.

La tabla queda así:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | ∞ | — |
| D | ∞ | — |
| E | ∞ | — |
| F | ∞ | — |
| V | ∞ | — |

P queda marcado como visitado.

![Primera iteración](../imagenes/Iteracion_1.png)

### 3.3.2. Segunda iteración: selección del vértice A:

Ahora debemos seleccionar el vértice no visitado que tenga la menor distancia provisional.

Tenemos:

- A = 350

- B = 520

- C, D, E, F y V = ∞

Por lo tanto, seleccionamos A, porque 350 es la menor distancia.

Revisamos los vecinos de A:

- P, con peso 350.

- C, con peso 400.

- D, con peso 600.

P ya está visitado, por lo que no necesitamos actualizarlo.

Actualización de C:

Calculamos la distancia acumulada desde P pasando por A:

C = 350+400 = 750

Como 750 es menor que infinito, actualizamos:

- Distancia de C = 750.

- Predecesor de C = A.

Actualización de D:

D = 350+600 = 950

Como 950 es menor que infinito, actualizamos:

- Distancia de D = 950.

- Predecesor de D = A.

La tabla queda así:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 950 | A |
| E | ∞ | — |
| F | ∞ | — |
| V | ∞ | — |

**A** queda marcado como visitado.

![Segunda iteración](../imagenes/Iteracion_2.png)

# **3.3.3. ****Tercera iteración: selección del vértice B**

Después de las dos primeras iteraciones tenemos:

- A = 350

- B = 520

- C = 750

- D = 950

- E = ∞

- F = ∞

- V = ∞

Seleccionamos B, porque tiene la menor distancia entre los vértices no visitados: 520.

Revisamos sus vecinos:

- P, peso 520.

- D, peso 220.

- E, peso 500.

P ya está visitado, por lo que no necesitamos actualizarlo

Actualización de D:

Anteriormente teníamos D = 950, pasando por A.

Ahora calculamos otra posibilidad pasando por B:

D = 520 + 220 = 740

Comparamos:

740 < 950

Encontramos un camino mejor, de menor costo.

Actualizamos:

- Distancia de D = 740.

- Predecesor de D = B.

Actualización de E:

E = 520 + 500 =1020

Como E tenía infinito, actualizamos:

- Distancia de E = 1020.

- Predecesor de E = B.

La tabla queda:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | ∞ | — |
| V | ∞ | — |

**B** queda marcado como visitado.

![Tercera iteración](../imagenes/Iteracion_3.png)

# **3.3.4. ****Cuarta iteración: selección del vértice D**

Ahora observamos las distancias de los vértices no visitados:

- C = 750

- D = 740

- E = 1020

- F = ∞

- V = ∞

Seleccionamos D, porque tiene la menor distancia: 740.

Revisamos sus vecinos:

- A, peso 600.

- B, peso 220.

- C, peso 250.

- E, peso 300.

- F, peso 180.

A y B ya están visitados, por lo que no necesitamos actualizarlos

Actualización de C:

C = 740+250 = 990

Comparamos con la distancia actual de C:

990 > 750

No actualizamos C. Su mejor distancia sigue siendo 750.

Actualización de E:

C = 740+300 = 1040

Comparamos:

1040 > 1020

No actualizamos E. Su mejor distancia sigue siendo 1020.

Actualización de F:

F = 740+180 = 920

Como F tenía infinito:

- Distancia de F = 920.

- Predecesor de F = D.

La tabla queda:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | 920 | D |
| V | ∞ | — |

**D** queda marcado como visitado.

![Cuarta iteración](../imagenes/Iteracion_4.png)

# **3.3.5. ****Quinta iteración: selección del vértice C**

Después de la cuarta iteración tenemos estas distancias:

- A = 350 (visitado).

- B = 520 (visitado).

- C = 750.

- D = 740 (visitado).

- E = 1020.

- F = 920.

- V = ∞.

Seleccionamos C, porque es el vértice no visitado con la menor distancia: 750.

Revisamos sus vecinos:

- A, peso 400.

- D, peso 250.

- F, peso 450.

A y D ya están visitados, por lo que no necesitamos actualizarlos

Actualización de F:

Calculamos la distancia pasando por C:

F = 750+450 = 1200

Pero F ya tiene una distancia de 920, encontrada anteriormente pasando por D.

Comparamos:

1200 > 920

Por lo tanto, no actualizamos F.

La tabla queda:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | 920 | D |
| V | ∞ | — |

**C** queda marcado como visitado.

![Quinta iteración](../imagenes/Iteracion_5.png)

# **3.3.6. ****Sexta iteración: selección del vértice F**

Ahora observamos los vértices no visitados:

- F = 920.

- E = 1020.

- V = ∞.

Seleccionamos F, porque tiene la menor distancia: 920.

Revisamos sus vecinos:

- C, peso 450.

- D, peso 180.

- E, peso 250.

- V, peso 390.

C y D ya están visitados.

Actualización de E:

E = 920+250 = 1170

Comparamos con la distancia actual de E:

1170 > 1020

No actualizamos E.

Actualización de V:

V = 920+390 = 1310

Como V tenía infinito, actualizamos:

- Distancia de V = 1310.

- Predecesor de V = F.

La tabla queda:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | 920 | D |
| V | 1310 | F |

**F** queda marcado como visitado.

![Sexta iteración](../imagenes/Iteracion_6.png)

# **3.3.7. ****Séptima iteración: selección del vértice E**

Ahora tenemos dos vértices sin visitar:

- E = 1020.

- V = 1310.

Seleccionamos E, porque tiene la menor distancia.

Revisamos sus vecinos:

- B, peso 500.

- D, peso 300.

- F, peso 250.

- V, peso 350.

B, D y F ya están visitados, por lo que no necesitamos actualizarlos.

Actualización de V:

Calculamos:

E = 1020+350 = 1370

Comparamos con la distancia actual de V:

1370 > 1310

No actualizamos V, porque ya conocemos un camino más económico.

La tabla queda:

| Vértice | Distancia | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | 920 | D |
| V | 1310 | F |

**E** queda marcado como visitado.

![Septima iteración](../imagenes/Iteracion_7.png)

# **3.3.8. ****Octava iteración: selección del vértice V**

Finalmente, el único vértice que falta por visitar es V, con una distancia provisional de 1310.

Se selecciona V con distancia 1310. Como es el destino, termina el algoritmo.

La distancia mínima desde P hasta V es: 1310 metros

![Octava iteración](../imagenes/Iteracion_8.png)

### 3.4. Reconstrucción de la ruta óptima

Una vez finalizado el algoritmo de Dijkstra, se utiliza la información de los predecesores para reconstruir el camino de menor costo desde el vértice de origen P hasta el vértice de destino V.

Para reconstruir la ruta, comenzamos desde el destino V y seguimos los predecesores registrados durante las iteraciones.

Los predecesores obtenidos son:

| Vértice | Predecesor |
| --- | --- |
| V | F |
| F | D |
| D | B |
| B | P |

Siguiendo esta información, realizamos el recorrido en sentido inverso:

- V tiene como predecesor a F.

- F tiene como predecesor a D.

- D tiene como predecesor a B.

- B tiene como predecesor a P.

Por lo tanto, invertimos el orden obtenido y encontramos la siguiente ruta:

Ruta mínima obtenida: P → B → D → F → V Grafo final

![Grafo Final](../imagenes/Grafo_final.png)

### 3.5. Cálculo del costo total de la ruta

Para determinar la distancia total, sumamos los pesos de las aristas que forman parte de la ruta encontrada.

| Conexión | Distancia |
| --- | --- |
| P – B | 520 m |
| B – D | 220 m |
| D – F | 180 m |
| F – V | 390 m |
| Total | 1310 m |

Realizamos la suma:

Camino Definitivo: 520+220+180+390 = 1310

Por lo tanto, la distancia mínima encontrada entre las sedes Príncipe y Villa Campestre es: 1310 m

### 3.6. Tabla final de resultados

Al finalizar las ocho iteraciones, obtenemos:

| Vértice | Distancia mínima | Predecesor |
| --- | --- | --- |
| P | 0 | — |
| A | 350 | P |
| B | 520 | P |
| C | 750 | A |
| D | 740 | B |
| E | 1020 | B |
| F | 920 | D |
| V | 1310 | F |

Estos valores representan las distancias mínimas desde el vértice de origen P hasta cada uno de los vértices del grafo.

### 3.7. Conclusión

Mediante la aplicación manual del algoritmo de Dijkstra se logró determinar la ruta de menor costo entre las sedes Príncipe y Villa Campestre. Durante el procedimiento se realizaron ocho selecciones de vértices, actualizando las distancias provisionales y sus respectivos predecesores cuando se encontraron caminos de menor costo.

El resultado obtenido fue la ruta P → B → D → F → V, con una distancia total de 1310 metros simulados. Esto demuestra cómo el algoritmo de Dijkstra permite encontrar caminos mínimos en grafos ponderados con pesos no negativos.