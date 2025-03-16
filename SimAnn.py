import math
import random
from TSPGenerator import generador
from Utils import calcular_distancia, generar_solucion_inicial

# Genera un vecino intercambiando dos ciudades
def obtenerVecino(solucion):
    vecino = solucion[:]
    i, j = random.sample(range(len(solucion)), 2)
    vecino[i], vecino[j] = vecino[j], vecino[i]
    return vecino

# Algoritmo Simulated Annealing
def simAnnealing(tsp, t0, tf, alpha):
    t = t0
    solucion = generar_solucion_inicial(len(tsp))
    distancia = calcular_distancia(solucion, tsp)

    mejores_distancias = []

    while t > tf:
        vecino = obtenerVecino(solucion)
        distancia_v = calcular_distancia(vecino, tsp)
        delta = distancia_v - distancia

        if delta < 0 or random.random() < math.exp(-delta / t):
            solucion, distancia = vecino, distancia_v

        mejores_distancias.append(distancia)
        t *= alpha

    return solucion, distancia, mejores_distancias


