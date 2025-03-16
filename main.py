import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from TSPGenerator import generador
from SimAnn import simAnnealing
from HillClimbing import hill_climbing_maxima_pendiente  # Asegúrate de tener este módulo
import Experiments  # Importa el archivo de experimentos

def crear_directorio_resultados(metodo):
    ruta = f"resultados/{metodo}"
    if not os.path.exists(ruta):
        os.makedirs(ruta)
    return ruta

def ejecutar_experimentos(metodo):
    num_ciudades = list(range(3, 21))
    alphas = [0.99, 0.9, 0.85, 0.8, 0.75]
    t0, tf = 1000, 0.1
    iteraciones = 10
    resultados = {alpha: {"Mejor": [], "Media": [], "Peor": []} for alpha in alphas}
    
    for alpha in alphas:
        for n in num_ciudades:
            tsp = generador(n)
            distancias_finales = []
            
            for _ in range(iteraciones):
                if metodo == "SimAnn":
                    _, distancia, _ = simAnnealing(tsp, t0, tf, alpha)
                elif metodo == "HillClimbing":
                    _, distancia = hill_climbing_maxima_pendiente(tsp)
                
                distancias_finales.append(distancia)
            
            resultados[alpha]["Mejor"].append(np.min(distancias_finales))
            resultados[alpha]["Media"].append(np.mean(distancias_finales))
            resultados[alpha]["Peor"].append(np.max(distancias_finales))
    
    return resultados

def main():
    print("Selecciona el método a ejecutar:")
    print("1. Simulated Annealing")
    print("2. Hill Climbing")
    opcion = input("Ingrese la opción (1 o 2): ")
    
    if opcion == "1":
        metodo = "SimAnn"
    elif opcion == "2":
        metodo = "HillClimbing"
    else:
        print("Opción inválida.")
        return
    
    print(f"Ejecutando {metodo}...")
    resultados = ejecutar_experimentos(metodo)
    ruta_resultados = crear_directorio_resultados(metodo)
    
    # Llamar a experiments.py para generar y guardar gráficos
    Experiments.generar_graficas(resultados, ruta_resultados)
    print(f"Gráficos guardados en {ruta_resultados}/")

if __name__ == "__main__":
    main()
