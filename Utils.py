import random

def calcular_distancia(ruta, matriz_distancias):
    if not ruta:  # Si la ruta está vacía
        return float('inf')  # Retorna un valor infinito o muy alto
    
    distancia_total = 0
    for i in range(len(ruta) - 1):
        distancia_total += matriz_distancias[ruta[i]][ruta[i + 1]]
    distancia_total += matriz_distancias[ruta[-1]][ruta[0]]  # Volver a la ciudad de origen
    return distancia_total

def generar_solucion_inicial(n):
    """
    Genera una solución inicial aleatoria para el problema TSP.
    """
    solucion = list(range(n))  # Lista de ciudades [0, 1, 2, ..., n-1]
    random.shuffle(solucion)  # Mezcla aleatoriamente
    return solucion

def obtener_vecino(solucion):
    """
    Genera un vecino intercambiando dos ciudades.
    """
    vecino = solucion[:]
    i, j = random.sample(range(len(solucion)), 2)
    vecino[i], vecino[j] = vecino[j], vecino[i]
    return vecino
    
