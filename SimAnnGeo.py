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

# Algoritmo Simulated Annealing (Geométrico)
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
alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
t0, tf = 1000, 0.1
iteraciones = 10

# Resultados para diferentes alphas
resultados = {alpha: {"Mejor": [], "Media": [], "Peor": [], "StdDev": []} for alpha in alphas}

# Calcular resultados para diferentes valores de alpha
for alpha in alphas:
    for n in num_ciudades:
        tsp = generador(n)
        distancias_finales = []

        for _ in range(iteraciones):
            _, distancia, _ = simAnnealing(tsp, t0, tf, alpha)
            distancias_finales.append(distancia)

        resultados[alpha]["Mejor"].append(np.min(distancias_finales))
        resultados[alpha]["Media"].append(np.mean(distancias_finales))
        resultados[alpha]["Peor"].append(np.max(distancias_finales))
        resultados[alpha]["StdDev"].append(np.std(distancias_finales))

# Mapa de colores basado en alpha
colors = cm.coolwarm(np.linspace(0, 1, len(alphas)))

alpha_fijo = 0.99
media = np.array(resultados[alpha_fijo]["Media"])
std_dev = np.array(resultados[alpha_fijo]["StdDev"])

# --- Gráfica 1: Mejor, Peor y Media con Desviación Estándar ---
plt.figure(figsize=(10, 5))
plt.plot(num_ciudades, resultados[alpha_fijo]["Mejor"], label=f"Mejor Distancia (α = {alpha_fijo})", color='green')
plt.plot(num_ciudades, resultados[alpha_fijo]["Peor"], label=f"Peor Distancia (α = {alpha_fijo})", color='red', linestyle='dashed')
plt.plot(num_ciudades, media, label=f"Distancia Media (α = {alpha_fijo})", color='blue')

# Banda de desviación estándar
plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

plt.title("Simulated Annealing - Mejor, Peor y Media con Desviación Estándar")
plt.xlabel("Número de ciudades (N)")
plt.ylabel("Distancia")
plt.xticks(range(2, 21, 2))  # Eje X ajustado para coincidir con las otras gráficas
plt.legend()
plt.grid()
plt.savefig("SimmAnnGeométrica.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráfica 2: Mejor y Peor Distancia para Diferentes Alphas ---
plt.figure(figsize=(10, 5))
for alpha, color in zip(alphas, colors):
    plt.plot(num_ciudades, resultados[alpha]["Mejor"], label=f"Mejor α={alpha}", color=color)
    plt.plot(num_ciudades, resultados[alpha]["Peor"], label=f"Peor α={alpha}", color=color, linestyle="dashed")

plt.title("Simulated Annealing - Mejor y Peor Distancia")
plt.xlabel("Número de ciudades (N)")
plt.ylabel("Distancia")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnGeométrica_Mejor_Distancia.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráfica 3: Distancia Promedio para Diferentes Alphas ---
plt.figure(figsize=(10, 5))
for alpha, color in zip(alphas, colors):
    plt.plot(num_ciudades, resultados[alpha]["Media"], label=f"Media α={alpha}", color=color)

plt.title("Simulated Annealing - Distancia Promedio")
plt.xlabel("Número de ciudades (N)")
plt.ylabel("Distancia Media")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnGeométrica_Distancia_Promedio.png", dpi=300, bbox_inches="tight")
plt.show()

# --- Gráfica 4: Óptimo Promedio para Diferentes Alphas ---
plt.figure(figsize=(10, 5))
for alpha, color in zip(alphas, colors):
    optimal_average = np.array(resultados[alpha]["Mejor"]) / np.array(resultados[alpha]["Peor"])
    plt.plot(num_ciudades, optimal_average, label=f"Óptimo α={alpha}", color=color)

plt.title("Simulated Annealing - Óptimo Promedio")
plt.xlabel("Número de ciudades (N)")
plt.ylabel("Óptimo Promedio")
plt.xticks(range(2, 21, 2))
plt.legend()
plt.grid()
plt.savefig("SimmAnnGeométrica_Óptimo_Promedio.png", dpi=300, bbox_inches="tight")
plt.show()
