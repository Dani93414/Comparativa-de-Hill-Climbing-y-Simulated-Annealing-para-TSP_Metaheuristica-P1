import math
import random
import time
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
    resultados = {M: {"Mejor": [], "Media": [], "Peor": [], "StdDev": [], "Convergencia": []} for M in valores_M}

    # Calcular resultados para diferentes valores de M
    for M in valores_M:
        tiempos_ejecucion = []

        for n in num_ciudades:
            tsp = generador(n)
            distancias_finales = []
            convergencias = []
            tiempos = []

            for _ in range(iteraciones):
                start_time = time.time()
                _, distancia, mejores_distancias = simAnnealingCauchy(tsp, t0, tf, M)
                tiempos.append(time.time() - start_time)
                distancias_finales.append(distancia)
                convergencias.append(mejores_distancias)
            tiempos_ejecucion.append(np.mean(tiempos))

            resultados[M]["Mejor"].append(np.min(distancias_finales))
            resultados[M]["Media"].append(np.mean(distancias_finales))
            resultados[M]["Peor"].append(np.max(distancias_finales))
            resultados[M]["StdDev"].append(np.std(distancias_finales))

             # Curva de convergencia promedio
            convergencias = np.array([np.interp(np.linspace(0, 1, 100), np.linspace(0, 1, len(c)), c) for c in convergencias])
            resultados[M]["Convergencia"].append(np.mean(convergencias, axis=0))


    # Crear directorio de resultados
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "SimAnnCauchy")
    os.makedirs(ruta_resultados, exist_ok=True)


    # Gráfica 1: Mejor, Peor y Media con Desviación Estándar para alpha fijo
    M_fijo = 2500  # Ejemplo de valor fijo de M
    media = np.array(resultados[M_fijo]["Media"])
    std_dev = np.array(resultados[M_fijo]["StdDev"])

    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, resultados[M_fijo]["Mejor"], label=f"Mejor Distancia (M={M_fijo})", color='green')
    plt.plot(num_ciudades, resultados[M_fijo]["Peor"], label=f"Peor Distancia (M={M_fijo})", color='red', linestyle='dashed')
    plt.plot(num_ciudades, media, label=f"Distancia Media (M={M_fijo})", color='blue')

    # Banda de desviación estándar
    plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

    plt.title("Simulated Annealing Cauchy- Mejor, Peor y Media con Desviación Estándar")
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Distancia")
    plt.xticks(range(2, 21, 2)) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Original_Results_Cauchy.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # --- Gráfica 2: Mejor y Peor Distancia ---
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
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnCauchy_Mejor_Distancia.png"), dpi=300, bbox_inches="tight")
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
    plt.savefig(os.path.join(ruta_resultados, "SimmAnnCauchy_Optimo_Promedio.png"), dpi=300, bbox_inches="tight")
    plt.show()
    
    # --- Gráfica 4: Convergencia del Algoritmo para M fijo ---
    M_fijo = 2500  # Ejemplo de valor fijo de M
    plt.figure(figsize=(10, 5))
    for i, n in enumerate(num_ciudades):
        plt.plot(resultados[M_fijo]["Convergencia"][i], label=f"{n} ciudades", alpha=0.6)
    
    plt.title(f"Convergencia del Algoritmo - M={M_fijo}")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend(loc="upper right", fontsize="small")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Convergence_Cauchy.png"), dpi=300, bbox_inches="tight")
    plt.show()
    
    # --- Gráfica 5: Evolución de la Mejor Distancia para Diferentes M (20 ciudades) ---
    plt.figure(figsize=(10, 5))
    for M, color in zip(valores_M, colors):
        plt.plot(resultados[M]["Convergencia"][-1], label=f"M={M}", color=color)
    
    plt.title("Evolución de la Mejor Distancia con Diferentes M (20 ciudades)")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Distance_Evolution_20_Cities_Cauchy.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # --- Gráfica 6: Gráfica tiempo de ejecución ---
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, tiempos_ejecucion, marker='s', linestyle='-', color='orange', label=f'Tiempo de ejecución ({iteraciones} iteraciones)')
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title(f"Tiempo de ejecución vs Número de ciudades - Cauchy ({iteraciones} iteraciones)")
    plt.grid()
    plt.legend()
    plt.savefig(os.path.join(ruta_resultados, f"Execution_Time_Cauchy_{iteraciones}.png"), dpi=300, bbox_inches="tight")
    plt.show()
