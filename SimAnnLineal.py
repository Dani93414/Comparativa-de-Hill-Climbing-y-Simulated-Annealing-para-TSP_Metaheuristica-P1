import math
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import os
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino

# Algoritmo Simulated Annealing (enfriamiento lineal)
def simAnnealing(tsp, t0, tf, beta):
    t = t0
    solucion = generar_solucion_inicial((len(tsp)))
    random.shuffle(solucion)
    distancia = calcular_distancia(solucion, tsp)
    
    mejores_distancias = []
    i = 0

    while t > tf:
        vecino = obtener_vecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)

        # Enfriamiento lineal
        t = t0 - i * beta
        i += 1

    return solucion, distancia, mejores_distancias

def GenerarGraficas():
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

    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnLineal")
    os.makedirs(ruta_resultados, exist_ok=True)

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
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Mejor_Distancia.png"), dpi=300, bbox_inches="tight")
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
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Distancia_Promedio.png"), dpi=300, bbox_inches="tight")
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
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Optimo_Promedio.png"), dpi=300, bbox_inches="tight")
    plt.show()
