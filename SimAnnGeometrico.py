import os
import math
import random
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino


# Generador de distancias entre ciudades con expansión de matriz
def generador(n, matriz_actual=None):
    if matriz_actual is None:
        matriz_actual = [[0 if i == j else max(10, min(1000, int(random.gauss(500, 150)))) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                matriz_actual[j][i] = matriz_actual[i][j]  # Asegurar simetría
        return matriz_actual

    num_ciudades_actual = len(matriz_actual)

    if num_ciudades_actual >= n:
        return [fila[:n] for fila in matriz_actual[:n]]

    nueva_matriz = [[0] * n for _ in range(n)]

    for i in range(num_ciudades_actual):
        for j in range(num_ciudades_actual):
            nueva_matriz[i][j] = matriz_actual[i][j]

    for i in range(n):
        for j in range(i + 1, n):
            if i >= num_ciudades_actual or j >= num_ciudades_actual:
                nueva_matriz[i][j] = nueva_matriz[j][i] = max(10, min(1000, int(random.gauss(500, 150))))

    return nueva_matriz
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

    # Matriz de distancias reutilizable
    matriz_tsp = None

    # Calcular resultados para diferentes valores de alpha
    for alpha in alphas:
        for n in num_ciudades:

            matriz_tsp = generador(n, matriz_tsp)  # Expandimos la matriz manteniendo datos previos

            print(f"\nMatriz de distancias para {n} ciudades:")
            for fila in matriz_tsp:
                print(fila)  # Imprimir la matriz para verificar su consistencia

            distancias_finales = []
            convergencias = []

            for _ in range(iteraciones):
                _, distancia, mejores_distancias = simAnnealing(matriz_tsp, t0, tf, alpha)
                distancias_finales.append(distancia)
                convergencias.append(mejores_distancias)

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
