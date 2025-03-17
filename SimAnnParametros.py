import random
import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# Generador de distancias entre ciudades
def generador(nCiudades):
    tsp = []
    for i in range(nCiudades):
        distancias = []
        for j in range(nCiudades):
            if j == i:
                distancias.append(0)
            elif j < i:
                distancias.append(tsp[j][i])
            else:
                distancias.append(random.randint(10, 1000))
        tsp.append(distancias)
    return tsp

# Evalúa la distancia de una solución dada
def evaluarSolucion(tsp, solucion):
    distancia = sum(tsp[solucion[i]][solucion[i+1]] for i in range(len(solucion)-1))
    distancia += tsp[solucion[-1]][solucion[0]]
    return distancia

# Genera un vecino intercambiando dos ciudades
def obtenerVecino(solucion):
    vecino = solucion[:]
    i, j = random.sample(range(len(solucion)), 2)
    vecino[i], vecino[j] = vecino[j], vecino[i]
    return vecino

# Simulated Annealing con enfriamiento geométrico
def simAnnealing(tsp, t0, tf, alpha):
    t = t0
    solucion = list(range(len(tsp)))
    random.shuffle(solucion)
    distancia = evaluarSolucion(tsp, solucion)

    mejores_distancias = []

    while t > tf:
        vecino = obtenerVecino(solucion)
        distancia_v = evaluarSolucion(tsp, vecino)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)
        t *= alpha

    return solucion, distancia, mejores_distancias

# Parámetros
num_ciudades = list(range(2, 21))
t0_values = [500, 1000, 1500, 2000, 2500]
tf_values = [0.01, 0.1, 1, 5, 10]
alpha = 0.99
iteraciones = 10

# --- Gráficas para t0 ---
resultados_t0 = {t0: {"Mejor": [], "Media": [], "Peor": []} for t0 in t0_values}

for t0 in t0_values:
    for n in num_ciudades:
        tsp = generador(n)
        distancias_finales = []

        for _ in range(iteraciones):
            _, distancia, _ = simAnnealing(tsp, t0, 0.1, alpha)
            distancias_finales.append(distancia)

        resultados_t0[t0]["Mejor"].append(np.min(distancias_finales))
        resultados_t0[t0]["Media"].append(np.mean(distancias_finales))
        resultados_t0[t0]["Peor"].append(np.max(distancias_finales))

# Mapa de colores para t0
colors = cm.plasma(np.linspace(0, 1, len(t0_values)))

# Mejor distancia para diferentes t0
plt.figure(figsize=(10, 5))
for t0, color in zip(t0_values, colors):
    plt.plot(num_ciudades, resultados_t0[t0]["Mejor"], label=f"t0={t0}", color=color)
plt.title("Simulated Annealing - Mejor Distancia para t0")
plt.xlabel("N")
plt.ylabel("Distancia")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Mejor_Distancia_T0.png", dpi=300, bbox_inches="tight")
plt.show()

# Distancia promedio para diferentes t0
plt.figure(figsize=(10, 5))
for t0, color in zip(t0_values, colors):
    plt.plot(num_ciudades, resultados_t0[t0]["Media"], label=f"t0={t0}", color=color)
plt.title("Simulated Annealing - Distancia Promedio para t0")
plt.xlabel("N")
plt.ylabel("Distancia Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Distancia_Promedio_T0.png", dpi=300, bbox_inches="tight")
plt.show()

# Óptimo promedio para diferentes t0
plt.figure(figsize=(10, 5))
for t0, color in zip(t0_values, colors):
    optimal_average = np.array(resultados_t0[t0]["Mejor"]) / np.array(resultados_t0[t0]["Peor"])
    plt.plot(num_ciudades, optimal_average, label=f"t0={t0}", color=color)
plt.title("Simulated Annealing - Óptimo Promedio para t0")
plt.xlabel("N")
plt.ylabel("Óptimo Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Óptimo_Promedio_T0.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráficas para tf ---
resultados_tf = {tf: {"Mejor": [], "Media": [], "Peor": []} for tf in tf_values}

for tf in tf_values:
    for n in num_ciudades:
        tsp = generador(n)
        distancias_finales = []

        for _ in range(iteraciones):
            _, distancia, _ = simAnnealing(tsp, 1000, tf, alpha)
            distancias_finales.append(distancia)

        resultados_tf[tf]["Mejor"].append(np.min(distancias_finales))
        resultados_tf[tf]["Media"].append(np.mean(distancias_finales))
        resultados_tf[tf]["Peor"].append(np.max(distancias_finales))

# Mapa de colores para tf
colors = cm.viridis(np.linspace(0, 1, len(tf_values)))

# Mejor distancia para diferentes tf
plt.figure(figsize=(10, 5))
for tf, color in zip(tf_values, colors):
    plt.plot(num_ciudades, resultados_tf[tf]["Mejor"], label=f"tf={tf}", color=color)
plt.title("Simulated Annealing - Mejor Distancia para tf")
plt.xlabel("N")
plt.ylabel("Distancia")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Mejor_Distancia_Tf.png", dpi=300, bbox_inches="tight")
plt.show()

# Distancia promedio para diferentes tf
plt.figure(figsize=(10, 5))
for tf, color in zip(tf_values, colors):
    plt.plot(num_ciudades, resultados_tf[tf]["Media"], label=f"tf={tf}", color=color)
plt.title("Simulated Annealing - Distancia Promedio para tf")
plt.xlabel("N")
plt.ylabel("Distancia Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Distancia_Promedio_Tf.png", dpi=300, bbox_inches="tight")
plt.show()

# Óptimo promedio para diferentes tf
plt.figure(figsize=(10, 5))
for tf, color in zip(tf_values, colors):
    optimal_average = np.array(resultados_tf[tf]["Mejor"]) / np.array(resultados_tf[tf]["Peor"])
    plt.plot(num_ciudades, optimal_average, label=f"tf={tf}", color=color)
plt.title("Simulated Annealing - Óptimo Promedio para tf")
plt.xlabel("N")
plt.ylabel("Óptimo Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("Óptimo_Promedio_Tf.png", dpi=300, bbox_inches="tight")
plt.show()
