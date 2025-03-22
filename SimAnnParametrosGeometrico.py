import numpy as np
import matplotlib.cm as cm
import os
import matplotlib.pyplot as plt
import seaborn as sns
import time
from TSPGenerator import generador
from SimAnnGeometrico import simAnnealingGeometrico

def GenerarGraficas(matriz_tsp):
    # Parámetros
    num_ciudades = list(range(2, len(matriz_tsp) + 1))
    t0_values = [500, 1000, 1500, 2000, 2500]
    tf_values = [0.01, 0.1, 1, 5, 10]
    alpha = 0.99
    iteraciones = 10

    # --- Gráficas para t0 ---
    resultados_t0 = {t0: {"Mejor": [], "Media": [], "Peor": []} for t0 in t0_values}

    for t0 in t0_values:
        for n in num_ciudades:
            submatriz_tsp = [row[:n] for row in matriz_tsp[:n]]
            distancias_finales = []

            for _ in range(iteraciones):
                _, distancia, _ = simAnnealingGeometrico(submatriz_tsp, t0, 0.1, alpha)
                distancias_finales.append(distancia)

            resultados_t0[t0]["Mejor"].append(np.min(distancias_finales))
            resultados_t0[t0]["Media"].append(np.mean(distancias_finales))
            resultados_t0[t0]["Peor"].append(np.max(distancias_finales))

    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnGeometricoParam")
    os.makedirs(ruta_resultados, exist_ok=True)

    # Mapa de colores para t0
    colors = cm.plasma(np.linspace(0, 1, len(t0_values)))

    # --- Gráfica 1: Mejor distancia para diferentes t0 ---
    plt.figure(figsize=(10, 5))
    for t0, color in zip(t0_values, colors):
        plt.plot(num_ciudades, resultados_t0[t0]["Mejor"], label=f"t0={t0}", color=color)
    plt.title("Simulated Annealing - Mejor Distancia para t0")
    plt.xlabel("N")
    plt.ylabel("Distancia")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Best_Distance_T0.png"))
    plt.show()

    # --- Gráfica 2: Distancia promedio para diferentes t0 ---
    plt.figure(figsize=(10, 5))
    for t0, color in zip(t0_values, colors):
        plt.plot(num_ciudades, resultados_t0[t0]["Media"], label=f"t0={t0}", color=color)
    plt.title("Simulated Annealing - Distancia Promedio para t0")
    plt.xlabel("N")
    plt.ylabel("Distancia Promedio")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Average_Distance_T0.png"))
    plt.show()

    # --- Gráfica 3: Óptimo promedio para diferentes t0 ---
    plt.figure(figsize=(10, 5))
    for t0, color in zip(t0_values, colors):
        optimal_average = np.array(resultados_t0[t0]["Mejor"]) / np.array(resultados_t0[t0]["Peor"])
        plt.plot(num_ciudades, optimal_average, label=f"t0={t0}", color=color)
    plt.title("Simulated Annealing - Óptimo Promedio para t0")
    plt.xlabel("N")
    plt.ylabel("Óptimo Promedio")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Optimal_Average_T0.png"))
    plt.show()

    # --- Gráficas para tf ---
    resultados_tf = {tf: {"Mejor": [], "Media": [], "Peor": []} for tf in tf_values}

    for tf in tf_values:
        for n in num_ciudades:
            submatriz_tsp = [row[:n] for row in matriz_tsp[:n]]
            distancias_finales = []

            for _ in range(iteraciones):
                _, distancia, _ = simAnnealingGeometrico(submatriz_tsp, 1000, tf, alpha)
                distancias_finales.append(distancia)

            resultados_tf[tf]["Mejor"].append(np.min(distancias_finales))
            resultados_tf[tf]["Media"].append(np.mean(distancias_finales))
            resultados_tf[tf]["Peor"].append(np.max(distancias_finales))

    # Mapa de colores para tf
    colors = cm.viridis(np.linspace(0, 1, len(tf_values)))

    # --- Gráfica 4: Mejor distancia para diferentes tf ---
    plt.figure(figsize=(10, 5))
    for tf, color in zip(tf_values, colors):
        plt.plot(num_ciudades, resultados_tf[tf]["Mejor"], label=f"tf={tf}", color=color)
    plt.title("Simulated Annealing - Mejor Distancia para tf")
    plt.xlabel("N")
    plt.ylabel("Distancia")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Best_Distance_Tf.png"))
    plt.show()

    # --- Gráfica 5: Distancia promedio para diferentes tf ---
    plt.figure(figsize=(10, 5))
    for tf, color in zip(tf_values, colors):
        plt.plot(num_ciudades, resultados_tf[tf]["Media"], label=f"tf={tf}", color=color)
    plt.title("Simulated Annealing - Distancia Promedio para tf")
    plt.xlabel("N")
    plt.ylabel("Distancia Promedio")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Average_Distance_Tf.png"))
    plt.show()

    # --- Gráfica 6: Óptimo promedio para diferentes tf ---
    plt.figure(figsize=(10, 5))
    for tf, color in zip(tf_values, colors):
        optimal_average = np.array(resultados_tf[tf]["Mejor"]) / np.array(resultados_tf[tf]["Peor"])
        plt.plot(num_ciudades, optimal_average, label=f"tf={tf}", color=color)
    plt.title("Simulated Annealing - Óptimo Promedio para tf")
    plt.xlabel("N")
    plt.ylabel("Óptimo Promedio")
    marcas_x = num_ciudades[::5]
    if num_ciudades[-1] not in marcas_x:
        marcas_x = np.append(marcas_x, num_ciudades[-1])
    plt.xticks(marcas_x) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Optimal_Average_Tf.png"))
    plt.show()
