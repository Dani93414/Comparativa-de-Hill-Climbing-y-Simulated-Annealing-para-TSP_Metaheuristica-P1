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

# Algoritmo Simulated Annealing (enfriamiento lineal)
def simAnnealing(tsp, t0, tf, beta):
    t = t0
    solucion = list(range(len(tsp)))
    random.shuffle(solucion)
    distancia = evaluarSolucion(tsp, solucion)

    mejores_distancias = []
    i = 0

    while t > tf:
        vecino = obtenerVecino(solucion)
        distancia_v = evaluarSolucion(tsp, vecino)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)

        # Enfriamiento lineal
        t = t0 - i * beta
        i += 1

    return solucion, distancia, mejores_distancias

# Parámetros
num_ciudades = list(range(2, 21))
betas = [0.1, 0.2, 0.3, 0.4, 0.5]
t0, tf = 1000, 0.1
iteraciones = 10

# Resultados para diferentes valores de beta
resultados = {beta: {"Mejor": [], "Media": [], "Peor": []} for beta in betas}

# Calcular resultados para diferentes valores de beta
for beta in betas:
    for n in num_ciudades:
        tsp = generador(n)
        distancias_finales = []

        for _ in range(iteraciones):
            _, distancia, _ = simAnnealing(tsp, t0, tf, beta)
            distancias_finales.append(distancia)

        resultados[beta]["Mejor"].append(np.min(distancias_finales))
        resultados[beta]["Media"].append(np.mean(distancias_finales))
        resultados[beta]["Peor"].append(np.max(distancias_finales))

# Mapa de colores basado en beta
colors = cm.coolwarm(np.linspace(0, 1, len(betas)))

# --- Gráfica 1: Mejor y Peor Distancia ---
plt.figure(figsize=(10, 5))
for beta, color in zip(betas, colors):
    plt.plot(num_ciudades, resultados[beta]["Mejor"], label=f"Mejor β={beta}", color=color)
    plt.plot(num_ciudades, resultados[beta]["Peor"], label=f"Peor β={beta}", color=color, linestyle="dashed")

plt.title("Simulated Annealing (Lineal) - Mejor y Peor Distancia")
plt.xlabel("N")
plt.ylabel("Distancia")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnLineal_Mejor_Distancia.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráfica 2: Distancia Promedio ---
plt.figure(figsize=(10, 5))
for beta, color in zip(betas, colors):
    plt.plot(num_ciudades, resultados[beta]["Media"], label=f"Media β={beta}", color=color)

plt.title("Simulated Annealing (Lineal) - Distancia Promedio")
plt.xlabel("N")
plt.ylabel("Distancia Media")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnLineal_Distancia_Promedio.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráfica 3: Óptimo Promedio ---
plt.figure(figsize=(10, 5))
for beta, color in zip(betas, colors):
    optimal_average = np.array(resultados[beta]["Mejor"]) / np.array(resultados[beta]["Peor"])
    plt.plot(num_ciudades, optimal_average, label=f"Óptimo β={beta}", color=color)

plt.title("Simulated Annealing (Lineal) - Óptimo Promedio")
plt.xlabel("N")
plt.ylabel("Óptimo Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnGeométrica_Óptimo_Promedio.png", dpi=300, bbox_inches="tight")
plt.show()
