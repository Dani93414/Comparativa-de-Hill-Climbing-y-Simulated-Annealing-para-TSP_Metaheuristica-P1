import random

def generador(nCiudades):
    tsp = [[0] * nCiudades for _ in range(nCiudades)]  # Inicializar matriz de ceros
    
    for i in range(nCiudades):
        for j in range(i + 1, nCiudades):
            distancia = random.randint(10, 1000)
            tsp[i][j] = tsp[j][i] = distancia  # Asegurar simetría
    
    return tsp

def main():
    tsp = generador(10)
    for i in tsp:
        print(i)

if __name__ == "__main__":
    main()
