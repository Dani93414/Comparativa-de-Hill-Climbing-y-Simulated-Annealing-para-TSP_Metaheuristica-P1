import random
import math
import numpy as np
import matplotlib.pyplot as plt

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

# Algoritmo Simulated Annealing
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
num_ciudades = list(range(3, 21))
alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
t0, tf = 1000, 0.1
iteraciones = 10

# Resultados para diferentes alphas
resultados = {alpha: {"Mejor": [], "Media": [], "Peor": []} for alpha in alphas}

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

# Graficas ORIGINALES para alpha = 0.99
alpha_fijo = 0.99

plt.figure(figsize=(12, 5))

# Mejor distancia para alpha = 0.99
plt.subplot(1, 2, 1)
plt.plot(num_ciudades, resultados[alpha_fijo]["Mejor"], label=f"Mejor Distancia (α = {alpha_fijo})", color='green')
plt.plot(num_ciudades, resultados[alpha_fijo]["Peor"], label=f"Peor Distancia (α = {alpha_fijo})", color='red')

plt.plot(num_ciudades, resultados[alpha_fijo]["Media"], label=f"Distancia Media (α = {alpha_fijo})", color='blue')
plt.title("Geometrica - Best Distance")
plt.xlabel("N")
plt.ylabel("Best Distance")
plt.legend()
plt.grid()

# Distancia promedio para alpha = 0.99
plt.subplot(1, 2, 2)
plt.plot(num_ciudades, resultados[alpha_fijo]["Media"], label=f"Distancia Media (α = {alpha_fijo})", color='blue')
plt.title("Geometrica - Average Distance")
plt.xlabel("N")
plt.ylabel("Average Distance")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("Original_Results.png")
plt.show()

# Graficas NUEVAS para comparación de valores de alpha
# Mejor distancia para diferentes alphas
plt.figure(figsize=(12, 5))
for alpha in alphas:
    plt.plot(num_ciudades, resultados[alpha]["Mejor"], label=f"α = {alpha}")
plt.title("Geometrica - Best Distance")
plt.xlabel("N")
plt.ylabel("Best Distance")
plt.legend(title="Key")
plt.grid()
plt.savefig("Best_Distance.png")
plt.show()

# Distancia promedio para diferentes alphas
plt.figure(figsize=(12, 5))
for alpha in alphas:
    plt.plot(num_ciudades, resultados[alpha]["Media"], label=f"α = {alpha}")
plt.title("Geometrica - Average Distance")
plt.xlabel("N")
plt.ylabel("Average Distance")
plt.legend(title="Key")
plt.grid()
plt.savefig("Average_Distance.png")
plt.show()

# Optimal Average para diferentes alphas
plt.figure(figsize=(12, 5))
for alpha in alphas:
    optimal_average = np.array(resultados[alpha]["Mejor"]) / np.array(resultados[alpha]["Peor"])
    plt.plot(num_ciudades, optimal_average, label=f"α = {alpha}")
plt.title("Geometrica - Optimal Average")
plt.xlabel("N")
plt.ylabel("Optimal Average")
plt.legend(title="Key")
plt.grid()
plt.savefig("Optimal_Average.png")
plt.show()