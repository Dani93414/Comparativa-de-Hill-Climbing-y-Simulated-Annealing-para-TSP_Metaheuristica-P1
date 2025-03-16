import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
import time
from TSPGenerator import generador
from SimAnn import simAnnealing

def generar_graficas(resultados, ruta_resultados):
    # Parámetros
    num_ciudades = list(range(3, 21))
    alphas = [0.99, 0.9, 0.85, 0.8, 0.75]

    # Gráficas originales para alpha = 0.99
    alpha_fijo = 0.99

    plt.figure(figsize=(12, 5))

    # Gráfica 1: Mejor y peor distancia para alpha = 0.99
    plt.subplot(1, 2, 1)
    plt.plot(num_ciudades, resultados[alpha_fijo]["Mejor"], label=f"Mejor Distancia (α = {alpha_fijo})", color='green')
    plt.plot(num_ciudades, resultados[alpha_fijo]["Peor"], label=f"Peor Distancia (α = {alpha_fijo})", color='red')
    plt.plot(num_ciudades, resultados[alpha_fijo]["Media"], label=f"Distancia Media (α = {alpha_fijo})", color='blue')
    plt.title("Geometrica - Best Distance")
    plt.xlabel("N")
    plt.ylabel("Best Distance")
    plt.legend()
    plt.grid()

    # Gráfica 2: Distancia promedio para alpha = 0.99
    plt.subplot(1, 2, 2)
    plt.plot(num_ciudades, resultados[alpha_fijo]["Media"], label=f"Distancia Media (α = {alpha_fijo})", color='blue')
    plt.title("Geometrica - Average Distance")
    plt.xlabel("N")
    plt.ylabel("Average Distance")
    plt.legend()
    plt.grid()

    plt.tight_layout()
    plt.savefig(os.path.join(ruta_resultados, "Original_Results.png"))
    plt.show()

    # Gráficas nuevas para comparación de valores de alpha

    # Gráfica 3: Mejor distancia para diferentes valores de alpha
    plt.figure(figsize=(12, 5))
    for alpha in alphas:
        plt.plot(num_ciudades, resultados[alpha]["Mejor"], label=f"α = {alpha}")
    plt.title("Geometrica - Best Distance")
    plt.xlabel("N")
    plt.ylabel("Best Distance")
    plt.legend(title="Key")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Best_Distance.png"))
    plt.show()

    # Gráfica 4: Distancia promedio para diferentes valores de alpha
    plt.figure(figsize=(12, 5))
    for alpha in alphas:
        plt.plot(num_ciudades, resultados[alpha]["Media"], label=f"α = {alpha}")
    plt.title("Geometrica - Average Distance")
    plt.xlabel("N")
    plt.ylabel("Average Distance")
    plt.legend(title="Key")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Average_Distance.png"))
    plt.show()

    # Gráfica 5: Relación entre mejor y peor distancia (Optimal Average) para diferentes valores de alpha
    plt.figure(figsize=(12, 5))
    for alpha in alphas:
        optimal_average = np.array(resultados[alpha]["Mejor"]) / np.array(resultados[alpha]["Peor"])
        plt.plot(num_ciudades, optimal_average, label=f"α = {alpha}")
    plt.title("Geometrica - Optimal Average")
    plt.xlabel("N")
    plt.ylabel("Optimal Average")
    plt.legend(title="Key")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Optimal_Average.png"))
    plt.show()


        