# Comparativa de Hill Climbing y Simulated Annealing para TSP — Metaheurística P1

Proyecto desarrollado para la asignatura de **Metaheurística**.

Este proyecto implementa distintas heurísticas y metaheurísticas en Python para resolver instancias del problema del viajante de comercio, conocido como **TSP**.

El objetivo es comparar el comportamiento de diferentes algoritmos de búsqueda local y enfriamiento simulado, analizando su rendimiento mediante métricas y gráficas.

---

## Descripción

El problema del viajante de comercio consiste en encontrar una ruta que visite un conjunto de ciudades una única vez y vuelva a la ciudad inicial, minimizando la distancia total recorrida.

El proyecto genera una matriz de distancias aleatoria y simétrica a partir del número de ciudades indicado por el usuario.

Cada solución representa una ruta posible entre las ciudades:

```txt id="0x2p91"
[ciudad_1, ciudad_2, ciudad_3, ..., ciudad_n]
```

La calidad de cada solución se evalúa mediante la **distancia total recorrida**, incluyendo el regreso a la ciudad de origen.

---

## Funcionalidades

* Generación automática de instancias TSP.
* Creación de matrices de distancias simétricas.
* Generación de soluciones iniciales aleatorias.
* Cálculo de la distancia total de una ruta.
* Generación de vecinos mediante intercambio de ciudades.
* Implementación de Hill Climbing.
* Implementación de Simulated Annealing.
* Comparación de diferentes variantes de enfriamiento.
* Ejecución de múltiples pruebas.
* Análisis de mejor, peor y media de las soluciones.
* Cálculo de desviación estándar.
* Generación automática de gráficas.
* Análisis de convergencia y rendimiento.

---

## Algoritmos implementados

### Hill Climbing

* Hill Climbing de máxima pendiente.
* Hill Climbing estocástico.

### Simulated Annealing

* Simulated Annealing con enfriamiento geométrico.
* Simulated Annealing con enfriamiento lineal.
* Simulated Annealing con enfriamiento Cauchy.
* Comparación de parámetros para enfriamiento geométrico.
* Comparación de parámetros para enfriamiento lineal.
* Comparación de parámetros para enfriamiento Cauchy.

---

## Estructura del proyecto

```txt id="6s7p44"
Practica1-MH/
├── main.py
├── TSPGenerator.py
├── Utils.py
├── HillClimbing.py
├── SimAnnGeometrico.py
├── SimAnnLineal.py
├── SimAnnCauchy.py
├── SimAnnParametrosGeometrico.py
├── SimAnnParametrosLineal.py
├── SimAnnParametrosCauchy.py
└── resultados/
```

---

## Tecnologías utilizadas

* Python
* NumPy
* Matplotlib

---

## Ejecución

Instala las dependencias principales:

```bash id="461unh"
pip install numpy matplotlib
```

Ejecuta el programa:

```bash id="shzlok"
python main.py
```

El programa solicitará el número de ciudades para generar la instancia TSP.

Después se mostrará un menú para elegir entre:

* Simulated Annealing,
* Hill Climbing,
* salir del programa.

---

## Resultados generados

Los resultados se guardan automáticamente en la carpeta:

```txt id="kdasn1"
resultados/
```

Dependiendo del algoritmo seleccionado, se generan carpetas como:

```txt id="0x04c0"
resultados/SimAnnGeometrico/
resultados/SimAnnLineal/
resultados/SimAnnCauchy/
resultados/SimAnnParamGeo/
resultados/SimAnnParamLineal/
resultados/SimAnnParamCauchy/
resultados/HillClimbing_MaxP/
resultados/HillClimbing_Est/
```

Para cada algoritmo se generan gráficas como:

* mejor distancia encontrada,
* peor distancia encontrada,
* distancia media,
* desviación estándar,
* convergencia del algoritmo,
* evolución de la mejor solución,
* histogramas de soluciones finales,
* comparación entre distintos parámetros.

---

## Objetivo académico

El proyecto permite estudiar cómo se comportan distintas heurísticas y metaheurísticas aplicadas al problema TSP, analizando:

* calidad de la solución,
* velocidad de convergencia,
* estabilidad entre ejecuciones,
* impacto del número de ciudades,
* influencia de los parámetros,
* diferencias entre búsqueda determinista y estocástica,
* comportamiento de los distintos esquemas de enfriamiento.

---

## Estado del proyecto

Proyecto académico funcional para experimentación con **Hill Climbing** y **Simulated Annealing** sobre instancias aleatorias del problema TSP.

---

## Autores

* Daniel Grande Rubio — [@Dani93414](https://github.com/Dani93414)
* Carlos de la Torre Frías — [@CarlosDT191](https://github.com/CarlosDT191)
* Manuel Eddy Ruiz Rivera — [@i12rurim](https://github.com/i12rurim)
