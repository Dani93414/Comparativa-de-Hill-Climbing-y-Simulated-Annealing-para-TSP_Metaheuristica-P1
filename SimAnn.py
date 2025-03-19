import os
import math
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino

# Algoritmo Simulated Annealing
def simAnnealing(tsp, t0, tf, alpha):
    t = t0
    solucion = generar_solucion_inicial(len(tsp))
    random.shuffle(solucion)
    distancia = calcular_distancia(solucion, tsp)

    mejores_distancias = []

    while t > tf:
        vecino = obtener_vecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)
        t *= alpha

    return solucion, distancia, mejores_distancias


def GenerarGraficas():
    # Parámetros
    num_ciudades = list(range(2, 21))
    alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
    t0, tf = 1000, 0.1
    iteraciones = 10

    # Inicialización de resultados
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

    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnn")
    os.makedirs(ruta_resultados, exist_ok=True)

    # Mapa de colores basado en alpha
    colors = cm.coolwarm(np.linspace(0, 1, len(alphas)))

    # Gráfica 1: Mejor, Peor y Media con Desviación Estándar para alpha fijo
    alpha_fijo = 0.99
    media = np.array(resultados[alpha_fijo]["Media"])
    std_dev = np.array(resultados[alpha_fijo]["StdDev"])

    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, resultados[alpha_fijo]["Mejor"], label=f"Mejor Distancia (α={alpha_fijo})", color='green')
    plt.plot(num_ciudades, resultados[alpha_fijo]["Peor"], label=f"Peor Distancia (α={alpha_fijo})", color='red', linestyle='dashed')
    plt.plot(num_ciudades, media, label=f"Distancia Media (α={alpha_fijo})", color='blue')

    # Banda de desviación estándar
    plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

    plt.title("Simulated Annealing - Mejor, Peor y Media con Desviación Estándar")
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Distancia")
    plt.xticks(range(2, 21, 2)) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Original_Results.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfica 2: Mejor y Peor Distancia para Diferentes Alphas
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
    plt.savefig(os.path.join(ruta_resultados, "Best_Distance.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfica 3: Distancia Promedio para Diferentes Alphas
    plt.figure(figsize=(10, 5))
    for alpha, color in zip(alphas, colors):
        plt.plot(num_ciudades, resultados[alpha]["Media"], label=f"Media α={alpha}", color=color)

    plt.title("Simulated Annealing - Distancia Promedio")
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Distancia Media")
    plt.xticks(range(2, 21, 2))
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Average_Distance.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfica 4: Óptimo Promedio para Diferentes Alphas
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
    plt.savefig(os.path.join(ruta_resultados, "Optimal_Average.png"), dpi=300, bbox_inches="tight")
    plt.show()
