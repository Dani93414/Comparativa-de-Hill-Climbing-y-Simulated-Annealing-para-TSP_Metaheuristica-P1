import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
import time
from TSPGenerator import generador
from SimAnn import simAnnealing

def generar_graficas(resultados, ruta_resultados):
    # Parámetros
    num_ciudades = list(range(2, 21))
    alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
    t0, tf = 1000, 0.1
    iteraciones = 10
    
    # Gráficas originales para alpha = 0.99
    alpha_fijo = 0.99
    
    # Mapa de colores basado en alpha
    colors = cm.coolwarm(np.linspace(0, 1, len(alphas)))
    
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
    plt.xticks(range(2, 21, 2)) 
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Original_Results.png"))
    plt.show()

    # Gráficas nuevas para comparación de valores de alpha
        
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
    plt.savefig(os.path.join(ruta_resultados, "Best_Distance.png"))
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
    plt.savefig(os.path.join(ruta_resultados, "Average_Distance.png"))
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
    plt.savefig(os.path.join(ruta_resultados, "Optimal_Average.png"))
    plt.show()

   


        
