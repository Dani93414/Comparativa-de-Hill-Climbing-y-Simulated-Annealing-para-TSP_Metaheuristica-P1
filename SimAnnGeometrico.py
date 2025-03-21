import os
import math
import random
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino

# Algoritmo Simulated Annealing
def simAnnealingGeometrico(tsp, t0, tf, alpha):
    t = t0
    solucion = generar_solucion_inicial(len(tsp))
    random.shuffle(solucion)
    distancia = calcular_distancia(solucion, tsp)

    mejores_distancias = []

    mejor_distancia = distancia  # Guarda la mejor distancia encontrada

    while t > tf:
        vecino = obtener_vecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejor_distancia = min(mejor_distancia, distancia)  # Guarda el mejor resultado visto hasta ahora
        mejores_distancias.append(mejor_distancia)  # Almacena siempre el mejor
        t *= alpha

    return solucion, distancia, mejores_distancias

def GenerarGraficas():
    # Parámetros
    num_ciudades = list(range(2, 21))
    alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
    t0, tf = 1000, 0.1
    iteraciones = 10

    # Inicialización de resultados
    resultados = {alpha: {"Mejor": [], "Media": [], "Peor": [], "StdDev": [], "Convergencia": []} for alpha in alphas}

    # Calcular resultados para diferentes valores de alpha
    for alpha in alphas:
        tiempos_ejecucion = []
        for n in num_ciudades:
            tsp = generador(n)
            distancias_finales = []
            convergencias = []
            tiempos = []

            for _ in range(iteraciones):
                start_time = time.time()
                _, distancia, mejores_distancias = simAnnealingGeometrico(tsp, t0, tf, alpha)
                tiempos.append(time.time() - start_time)
                distancias_finales.append(distancia)
                convergencias.append(mejores_distancias)
            tiempos_ejecucion.append(np.mean(tiempos))

            resultados[alpha]["Mejor"].append(np.min(distancias_finales))
            resultados[alpha]["Media"].append(np.mean(distancias_finales))
            resultados[alpha]["Peor"].append(np.max(distancias_finales))
            resultados[alpha]["StdDev"].append(np.std(distancias_finales))

            # Guardar la curva de convergencia promedio para este número de ciudades
            convergencias = np.array([np.interp(np.linspace(0, 1, 100), np.linspace(0, 1, len(c)), c) for c in convergencias])
            resultados[alpha]["Convergencia"].append(np.mean(convergencias, axis=0))

    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnGeometrico")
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

    # Gráfica 3: Óptimo Promedio para Diferentes Alphas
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

    # Gráfica 4: Convergencia del Algoritmo para alpha fijo
    alpha_fijo = 0.99
    plt.figure(figsize=(10, 5))
    for i, n in enumerate(num_ciudades):
        plt.plot(resultados[alpha_fijo]["Convergencia"][i], label=f"{n} ciudades", alpha=0.6)

    plt.title(f"Convergencia del Algoritmo - α={alpha_fijo}")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend(loc="upper right", fontsize="small")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Convergence.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfica 5: Evolución de la Mejor Distancia para Diferentes Alphas (20 ciudades)
    plt.figure(figsize=(10, 5))
    for alpha, color in zip(alphas, colors):
        plt.plot(resultados[alpha]["Convergencia"][-1], label=f"α={alpha}", color=color)

    plt.title("Evolución de la Mejor Distancia con Diferentes Alphas (20 ciudades)")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Distance_Evolution_20_Cities.png"), dpi=300, bbox_inches="tight")
    plt.show()


    # --- Gráfica 6: Gráfica tiempo de ejecución ---
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, tiempos_ejecucion, marker='s', linestyle='-', color='orange', label=f'Tiempo de ejecución ({iteraciones} iteraciones)')
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title(f"Tiempo de ejecución vs Número de ciudades - Geométrica ({iteraciones} iteraciones)")
    plt.grid()
    plt.legend()
    plt.savefig(os.path.join(ruta_resultados, f"Execution_Time_Geométrica_{iteraciones}.png"), dpi=300, bbox_inches="tight")
    plt.show()
