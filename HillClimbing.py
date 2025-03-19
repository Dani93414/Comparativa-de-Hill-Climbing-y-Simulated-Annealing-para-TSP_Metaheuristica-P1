import random
import os
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial

def obtener_vecinos(ruta):
    """
    Genera vecinos intercambiando dos ciudades en la ruta.
    """
    vecinos = []
    for i in range(len(ruta)):
        for j in range(i + 1, len(ruta)):
            vecino = ruta[:]
            vecino[i], vecino[j] = vecino[j], vecino[i]
            vecinos.append(vecino)
    return vecinos

def hill_climbing_maxima_pendiente(matriz_distancias):
    """
    Algoritmo Hill Climbing con máxima pendiente.
    """
    mejor_ruta = generar_solucion_inicial(len(matriz_distancias))
    mejor_distancia = calcular_distancia(mejor_ruta, matriz_distancias)
    mejores_distancias = [mejor_distancia]  
    
    while True:
        vecinos = obtener_vecinos(mejor_ruta)
        mejor_vecino = min(vecinos, key=lambda ruta: calcular_distancia(ruta, matriz_distancias))
        mejor_vecino_distancia = calcular_distancia(mejor_vecino, matriz_distancias)
        
        if mejor_vecino_distancia >= mejor_distancia:
            break  
        
        mejor_ruta, mejor_distancia = mejor_vecino, mejor_vecino_distancia
        mejores_distancias.append(mejor_distancia)
    
    return mejor_ruta, mejor_distancia, mejores_distancias

def hill_climbing_estocastico(matriz_distancias, iteraciones=1000):
    """
    Algoritmo Hill Climbing estocástico con registro de mejores distancias.
    """
    mejor_ruta = generar_solucion_inicial(len(matriz_distancias))
    mejor_distancia = calcular_distancia(mejor_ruta, matriz_distancias)
    mejores_distancias = [mejor_distancia] 

    for _ in range(iteraciones):
        vecinos = obtener_vecinos(mejor_ruta)
        vecino_aleatorio = random.choice(vecinos)
        vecino_distancia = calcular_distancia(vecino_aleatorio, matriz_distancias)

        if vecino_distancia < mejor_distancia:
            mejor_ruta, mejor_distancia = vecino_aleatorio, vecino_distancia

        mejores_distancias.append(mejor_distancia)  

    return mejor_ruta, mejor_distancia, mejores_distancias

# Generar gráficas para Hill Climbing Máxima Pendiente
def GenerarGraficasMaxP():
    num_ciudades = list(range(5, 21))
    iteraciones = 100
    tiempos_ejecucion = []

    # Diccionario para almacenar los resultados de las métricas
    resultados = {
        "Mejor": [],
        "Media": [],
        "Peor": [],
        "StdDev": [],
        "Convergencia": []
    }

    for n in num_ciudades:
        matriz_distancias = generador(n)
        distancias_finales = []
        convergencias = []
        tiempos = []

        for _ in range(iteraciones):
            start_time = time.time()
            _, distancia, mejores_distancias = hill_climbing_maxima_pendiente(matriz_distancias)
            tiempos.append(time.time() - start_time)
            distancias_finales.append(distancia)
            convergencias.append(mejores_distancias)
        tiempos_ejecucion.append(np.mean(tiempos))

        resultados["Mejor"].append(np.min(distancias_finales))
        resultados["Media"].append(np.mean(distancias_finales))
        resultados["Peor"].append(np.max(distancias_finales))
        resultados["StdDev"].append(np.std(distancias_finales))

        convergencias = np.array([np.interp(np.linspace(0, 1, 100), np.linspace(0, 1, len(c)), c) for c in convergencias])
        resultados["Convergencia"].append(np.mean(convergencias, axis=0))

    ruta_resultados = os.path.join(os.getcwd(), "resultados", "HillClimbing_MaxP")
    os.makedirs(ruta_resultados, exist_ok=True)

    # Gráfico de mejor, peor y media con desviación estándar
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, resultados["Mejor"], label="Mejor Distancia", color='green')
    plt.plot(num_ciudades, resultados["Peor"], label="Peor Distancia", color='red', linestyle='dashed')
    media = np.array(resultados["Media"])
    std_dev = np.array(resultados["StdDev"])
    plt.plot(num_ciudades, media, label="Distancia Media", color='blue')
    plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

    plt.title("Hill Climbing Máxima Pendiente - Mejor, Peor y Media con Desviación Estándar")
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Distancia")
    plt.xticks(range(5, 21, 2))
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Results_MaxP.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfico de convergencia del algoritmo
    plt.figure(figsize=(10, 5))
    for i, n in enumerate(num_ciudades):
        plt.plot(resultados["Convergencia"][i], label=f"{n} ciudades", alpha=0.6)

    plt.title("Convergencia del Algoritmo Hill Climbing Máxima Pendiente")
    plt.xlabel("Iteraciones Normalizadas")
    plt.ylabel("Mejor Distancia Encontrada")
    plt.legend(loc="upper right", fontsize="small")
    plt.grid()
    plt.savefig(os.path.join(ruta_resultados, "Convergence_MaxP.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Gráfico de tiempos de ejecución
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, tiempos_ejecucion, marker='o', linestyle='-', color='purple', label='Tiempo de ejecución')
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title("Tiempo de ejecución vs Número de ciudades - Máxima Pendiente")
    plt.grid()
    plt.legend()
    plt.savefig(os.path.join(ruta_resultados, "Execution_Time_MaxP.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Histograma de soluciones finales
    plt.figure(figsize=(10, 5))
    plt.hist(distancias_finales, bins=15, color='skyblue', edgecolor='black', alpha=0.7)
    plt.xlabel("Distancia Final")
    plt.ylabel("Frecuencia")
    plt.title("Histograma de Soluciones Finales - Hill Climbing Estocástico")
    plt.grid()
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "HillClimbing_Est")
    os.makedirs(ruta_resultados, exist_ok=True)
    plt.savefig(os.path.join(ruta_resultados, "Histogram_MaxP.png"), dpi=300, bbox_inches="tight")
    plt.show()


def GenerarGraficasEst():
    num_ciudades = list(range(5, 21))
    iteraciones_totales = [100, 500, 1000]
    iteraciones_convergencia = 100  # Fijar el número de iteraciones para la gráfica de convergencia

    resultados = {
        "Iteraciones": {},
        "Convergencia": {}
    }

    for it in iteraciones_totales:
        tiempos_ejecucion = []
        resultados["Iteraciones"][it] = {
            "Mejor": [],
            "Media": [],
            "Peor": [],
            "StdDev": []
        }
        if it == iteraciones_convergencia:
            resultados["Convergencia"][it] = []

        for n in num_ciudades:
            matriz_distancias = generador(n)
            distancias_finales = []
            convergencias = []
            tiempos = []

            for _ in range(10): #Cambiar aqui numero de ejecuciones para ver la variabilidad
                start_time = time.time()
                _, distancia, mejores_distancias = hill_climbing_estocastico(matriz_distancias, iteraciones=it)
                tiempos.append(time.time() - start_time)                
                distancias_finales.append(distancia)
                if it == iteraciones_convergencia:
                    convergencias.append(mejores_distancias)
            tiempos_ejecucion.append(np.mean(tiempos))

            resultados["Iteraciones"][it]["Mejor"].append(np.min(distancias_finales))
            resultados["Iteraciones"][it]["Media"].append(np.mean(distancias_finales))
            resultados["Iteraciones"][it]["Peor"].append(np.max(distancias_finales))
            resultados["Iteraciones"][it]["StdDev"].append(np.std(distancias_finales))

            if it == iteraciones_convergencia:
                convergencias = np.array([np.interp(np.linspace(0, 1, 100), np.linspace(0, 1, len(c)), c) for c in convergencias])
                resultados["Convergencia"][it].append(np.mean(convergencias, axis=0))

    ruta_resultados = os.path.join(os.getcwd(), "resultados", "HillClimbing_Est")
    os.makedirs(ruta_resultados, exist_ok=True)

    # Graficar mejor, peor y media con desviación estándar para cada iteración
    for it in iteraciones_totales:
        plt.figure(figsize=(10, 5))
        plt.plot(num_ciudades, resultados["Iteraciones"][it]["Mejor"], label="Mejor Distancia", color='green')
        plt.plot(num_ciudades, resultados["Iteraciones"][it]["Peor"], label="Peor Distancia", color='red', linestyle='dashed')
        media = np.array(resultados["Iteraciones"][it]["Media"])
        std_dev = np.array(resultados["Iteraciones"][it]["StdDev"])
        plt.plot(num_ciudades, media, label="Distancia Media", color='blue')
        plt.fill_between(num_ciudades, media - std_dev, media + std_dev, color='blue', alpha=0.2, label="Desviación Estándar")

        plt.title(f"Hill Climbing Estocástico ({it} Iteraciones) - Mejor, Peor y Media")
        plt.xlabel("Número de ciudades (N)")
        plt.ylabel("Distancia")
        plt.xticks(range(5, 21, 2))
        plt.legend()
        plt.grid()
        plt.savefig(os.path.join(ruta_resultados, f"Results_Est_{it}.png"), dpi=300, bbox_inches="tight")
        plt.show()

    # Graficar la convergencia solo para 100 iteraciones
    if iteraciones_convergencia in resultados["Convergencia"]:
        plt.figure(figsize=(10, 5))
        for i, n in enumerate(num_ciudades):
            plt.plot(resultados["Convergencia"][iteraciones_convergencia][i], label=f"{n} ciudades", alpha=0.6)

        plt.title("Convergencia del Algoritmo Hill Climbing Estocástico")
        plt.xlabel("Iteraciones Normalizadas")
        plt.ylabel("Mejor Distancia Encontrada")
        plt.legend(loc="upper right", fontsize="small")
        plt.grid()
        plt.savefig(os.path.join(ruta_resultados, "Convergence_Est_100.png"), dpi=300, bbox_inches="tight")
        plt.show()

    # Graficar tiempo de ejecución
    plt.figure(figsize=(10, 5))
    plt.plot(num_ciudades, tiempos_ejecucion, marker='s', linestyle='-', color='orange', label=f'Tiempo de ejecución ({it} iteraciones)')
    plt.xlabel("Número de ciudades (N)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title(f"Tiempo de ejecución vs Número de ciudades - Estocástico ({it} iteraciones)")
    plt.grid()
    plt.legend()
    plt.savefig(os.path.join(ruta_resultados, f"Execution_Time_Est_{it}.png"), dpi=300, bbox_inches="tight")
    plt.show()

    # Histograma de soluciones finales
    plt.figure(figsize=(10, 5))
    plt.hist(distancias_finales, bins=15, color='skyblue', edgecolor='black', alpha=0.7)
    plt.xlabel("Distancia Final")
    plt.ylabel("Frecuencia")
    plt.title("Histograma de Soluciones Finales - Hill Climbing Estocástico")
    plt.grid()
    ruta_resultados = os.path.join(os.getcwd(), "resultados", "HillClimbing_Est")
    os.makedirs(ruta_resultados, exist_ok=True)
    plt.savefig(os.path.join(ruta_resultados, "Histogram_Est.png"), dpi=300, bbox_inches="tight")
    plt.show()