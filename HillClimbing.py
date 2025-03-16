import random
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
    
    while True:
        vecinos = obtener_vecinos(mejor_ruta)
        mejor_vecino = min(vecinos, key=lambda ruta: calcular_distancia(ruta, matriz_distancias))
        mejor_vecino_distancia = calcular_distancia(mejor_vecino, matriz_distancias)
        
        if mejor_vecino_distancia >= mejor_distancia:
            break  # No hay mejora, terminamos
        
        mejor_ruta, mejor_distancia = mejor_vecino, mejor_vecino_distancia
    
    return mejor_ruta, mejor_distancia

def hill_climbing_estocastico(matriz_distancias, iteraciones=1000):
    """
    Algoritmo Hill Climbing estocástico.
    """
    mejor_ruta = generar_solucion_inicial(len(matriz_distancias))
    mejor_distancia = calcular_distancia(mejor_ruta, matriz_distancias)
    
    for _ in range(iteraciones):
        vecinos = obtener_vecinos(mejor_ruta)
        vecino_aleatorio = random.choice(vecinos)
        vecino_distancia = calcular_distancia(vecino_aleatorio, matriz_distancias)
        
        if vecino_distancia < mejor_distancia:
            mejor_ruta, mejor_distancia = vecino_aleatorio, vecino_distancia
    
    return mejor_ruta, mejor_distancia
