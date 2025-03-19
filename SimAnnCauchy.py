import math
import random
from TSPGenerator import generador
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import os
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino

# Algoritmo Simulated Annealing con enfriamiento Cauchy modificado
def simAnnealingCauchy(tsp, t0, tf, M):
    beta = (t0 - tf) / (M * t0 * tf)  # Cálculo de beta según la fórmula
    t = t0
    solucion = generar_solucion_inicial((len(tsp)))
    random.shuffle(solucion)
    distancia = calcular_distancia(solucion, tsp)

    mejores_distancias = []

    for i in range(M):  # Iteramos un número fijo de veces M
        vecino = obtener_vecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)

        # Actualización de temperatura con Cauchy modificado
        t = t / (1 + beta * t)

        if t <= tf:  # Detenemos si la temperatura llega al límite inferior
            break

    return solucion, distancia, mejores_distancias

def GenerarGraficas():
    # Parámetros iniciales
    num_ciudades = list(range(2, 21))
    t0, tf = 1000, 0.1
    iteraciones = 10

    # Diferentes valores del parámetro M
    valores_M = [100, 500, 1000, 2000, 2500]  # Valores de M
    colors = cm.coolwarm(np.linspace(0, 1, len(valores_M)))  # Mapa de colores

    # Resultados para diferentes valores de M
    resultados = {M: {"Mejor": [], "Media": [], "Peor": []} for M in valores_M}

    # Calcular resultados para diferentes valores de M
    for M in valores_M:
        for n in num_ciudades:
            tsp = generador(n)
            distancias_finales = []

            for _ in range(iteraciones):
                _, distancia, _ = simAnnealingCauchy(tsp, t0, tf, M)
                distancias_finales.append(distancia)

            resultados[M]["Mejor"].append(np.min(distancias_finales))
            resultados[M]["Media"].append(np.mean(distancias_finales))
            resultados[M]["Peor"].append(np.max(distancias_finales))

    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnCauchy")
    os.makedirs(ruta_resultados, exist_ok=True)

    # --- Gráfica 1: Mejor y Peor Distancia ---
    plt.figure(figsize=(10, 5))
    for M, color in zip(valores_M, colors):
        plt.plot(num_ciudades, resultados[M]["Mejor"], label=f"Mejor M={M}", color=color)
        plt.plot(num_ciudades, resultados[M]["Peor"], label=f"Peor M={M}", color=color, linestyle="dashed")

    plt.title("Simulated Annealing - Mejor y Peor Distancia (Cauchy Modificado)")
    plt.xlabel("N")
    plt.ylabel("Distancia")
    plt.xticks(range(2, 21, 2))  # Eje X con valores de 1 a 20 de 2 en 2
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Mejor_Distancia.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # --- Gráfica 2: Distancia Promedio ---
    plt.figure(figsize=(10, 5))
    for M, color in zip(valores_M, colors):
        plt.plot(num_ciudades, resultados[M]["Media"], label=f"Media M={M}", color=color)

    plt.title("Simulated Annealing - Distancia Promedio (Cauchy Modificado)")
    plt.xlabel("N")
    plt.ylabel("Distancia Media")
    plt.xticks(range(2, 21, 2))
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Distancia_Promedio.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # --- Gráfica 3: Óptimo Promedio ---
    plt.figure(figsize=(10, 5))
    for M, color in zip(valores_M, colors):
        optimal_average = np.array(resultados[M]["Mejor"]) / np.array(resultados[M]["Peor"])
        plt.plot(num_ciudades, optimal_average, label=f"Óptimo M={M}", color=color)

    plt.title("Simulated Annealing - Óptimo Promedio (Cauchy Modificado)")
    plt.xlabel("N")
    plt.ylabel("Óptimo Promedio")
    plt.xticks(range(2, 21, 2))
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnLineal_Optimo_Promedio.png"), dpi=300, bbox_inches="tight")
    plt.show()
