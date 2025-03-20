import math
import random
import time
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
    resultados = {beta: {"Mejor": [], "Media": [], "Peor": [], "StdDev": [], "Convergencia": []} for beta in betas}

    # Calcular resultados para diferentes valores de beta
    for beta in betas:
        tiempos_ejecucion = []
        for n in num_ciudades:
            tsp = generador(n)
            distancias_finales = []
            convergencias = []
            tiempos = []
    
            for _ in range(iteraciones):
                start_time = time.time()
                _, distancia, mejores_distancias = simAnnealing(tsp, t0, tf, beta)
                tiempos.append(time.time() - start_time)
                distancias_finales.append(distancia)
                convergencias.append(mejores_distancias)
            tiempos_ejecucion.append(np.mean(tiempos))

    
            resultados[beta]["Mejor"].append(np.min(distancias_finales))
            resultados[beta]["Media"].append(np.mean(distancias_finales))
            resultados[beta]["Peor"].append(np.max(distancias_finales))
            resultados[beta]["StdDev"].append(np.std(distancias_finales))

              # Guardar la curva de convergencia promedio para este número de ciudades
            convergencias = np.array([np.interp(np.linspace(0, 1, 100), np.linspace(0, 1, len(c)), c) for c in convergencias]) 
            resultados[beta]["Convergencia"].append(np.mean(convergencias, axis=0))


    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnLineal")
    os.makedirs(ruta_resultados, exist_ok=True)

    # Mapa de colores basado en beta
    colors = cm.coolwarm(np.linspace(0, 1, len(betas)))


    # Gráfica 1: Mejor, Peor y Media con Desviación Estándar para alpha fijo
    beta_fijo = 0.1  # Ejemplo de valor fijo de M
    media = np.array(resultados[beta_fijo]["Media"])
    std_dev = np.array(resultados[beta_fijo]["StdDev"])

    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, resultados[beta_fijo]["Mejor"], label=f"Mejor Distancia (M={beta_fijo})", color='green')
    plt.plot(num_ciudades, resultados[beta_fijo]["Peor"], label=f"Peor Distancia (M={beta_fijo})", color='red', linestyle='dashed')
    plt.plot(num_ciudades, media, label=f"Distancia Media (M={beta_fijo})", color='blue')

    # Banda de desviación estándar
    plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

    plt.title("Simulated Annealing Lineal- Mejor, Peor y Media con Desviación Estándar")
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Distancia")
    plt.xticks(range(2, 21, 2)) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Original_Results_Lineal.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # --- Gráfica 2: Mejor y Peor Distancia ---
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
    
    # --- Gráfica 4: Convergencia del Algoritmo para beta fijo ---
    beta_fijo = 0.1  # Ejemplo de valor fijo de beta
    plt.figure(figsize=(10, 5))
    for i, n in enumerate(num_ciudades):
        plt.plot(resultados[beta_fijo]["Convergencia"][i], label=f"{n} ciudades", alpha=0.6)
    
    plt.title(f"Convergencia del Algoritmo - beta={beta_fijo}")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend(loc="upper right", fontsize="small")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Convergence_Lineal.png"), dpi=300, bbox_inches="tight")
    plt.show()
    
    # --- Gráfica 5: Evolución de la Mejor Distancia para Diferentes betas (20 ciudades) ---  
    plt.figure(figsize=(10, 5))
    for beta, color in zip(betas, colors):
        plt.plot(resultados[beta]["Convergencia"][-1], label=f"beta={beta}", color=color)
    
    plt.title("Evolución de la Mejor Distancia con Diferentes betas (20 ciudades)")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Distance_Evolution_20_Cities_Lineal.png"), dpi=300, bbox_inches="tight")
    plt.show()


    # --- Gráfica 6: Gráfica tiempo de ejecución ---
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, tiempos_ejecucion, marker='s', linestyle='-', color='orange', label=f'Tiempo de ejecución ({iteraciones} iteraciones)')
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title(f"Tiempo de ejecución vs Número de ciudades - Lineal ({iteraciones} iteraciones)")
    plt.grid()
    plt.legend()
    plt.savefig(os.path.join(ruta_resultados, f"Execution_Time_Est_{iteraciones}.png"), dpi=300, bbox_inches="tight")
    plt.show()
