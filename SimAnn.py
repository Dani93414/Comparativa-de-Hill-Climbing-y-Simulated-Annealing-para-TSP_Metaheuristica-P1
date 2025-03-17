import math
import random
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial, obtener_vecino

# Algoritmo Simulated Annealing
def simAnnealing(tsp, t0, tf, alpha):
    t = t0
    solucion = generar_solucion_inicial(len(tsp))
    distancia = calcular_distancia(solucion, tsp)

    mejores_distancias = []

    while t > tf:
        vecino = obtener_vecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)
        t *= alpha

    return solucion, distancia, mejores_distancias


