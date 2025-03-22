import os
from TSPGenerator import generador


nCiudades = int(input("Ingrese el número de ciudades: "))
matriz_distancias = generador(nCiudades)

def menu_principal():
    while True:
        print("\n--- Menú Principal ---")
        print("1. Simulated Annealing")
        print("2. Hill Climbing")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            menu_simulated_annealing()
        elif opcion == "2":
            menu_hill_climbing()
        elif opcion == "3":
            print("\nSaliendo del programa...")
            break
        else:
            print("\nOpción no válida. Intente de nuevo.")

def menu_simulated_annealing():
    while True:
        print("\n--- Simulated Annealing ---")
        print("1. SimAnn Geométrico")
        print("2. SimAnn Lineal")
        print("3. SimAnn Cauchy")
        print("4. SimAnn Parámetros")
        print("5. Volver al menú principal")
        opcion = input("Seleccione un algoritmo: ")
        
        if opcion == "1":
            ejecutar_simann()
        elif opcion == "2":
            ejecutar_simann_lineal()
        elif opcion == "3":
            ejecutar_simann_cauchy()
        elif opcion == "4":
            ejecutar_simann_parametros()
        elif opcion == "5":
            break
        else:
            print("\nOpción no válida. Intente de nuevo.")

def menu_hill_climbing():
    while True:
        print("\n--- Hill Climbing ---")
        print("1. Hill Climbing Máxima Pendiente")
        print("2. Hill Climbing Estocástico")
        print("3. Volver al menú principal")
        opcion = input("Seleccione un algoritmo: ")
        
        if opcion == "1":
            ejecutar_hill_climbing_maxp()
        elif opcion == "2":
            ejecutar_hill_climbing_est()
        elif opcion == "3":
            break
        else:
            print("\nOpción no válida. Intente de nuevo.")

def ejecutar_simann():
    from SimAnnGeometrico import GenerarGraficas
    print("\nEjecutando SimAnnGeometrico...")
    GenerarGraficas(matriz_distancias)
    print("\nGráficos generados en /resultados/SimAnnGeometrico")

def ejecutar_simann_lineal():
    from SimAnnLineal import GenerarGraficas
    print("\nEjecutando SimAnnLineal...")
    GenerarGraficas(matriz_distancias)
    print("\nGráficos generados en /resultados/SimAnnLineal")

def ejecutar_simann_cauchy():
    from SimAnnCauchy import GenerarGraficas
    print("\nEjecutando SimAnnCauchy...")
    GenerarGraficas(matriz_distancias)
    print("\nGráficos generados en /resultados/SimAnnCauchy")

def ejecutar_simann_parametros():
    from SimAnnParametros import GenerarGraficas
    print("\nEjecutando SimAnnParametros...")
    GenerarGraficas(matriz_distancias)
    print("\nGráficos generados en /resultados/SimAnnParam")

def ejecutar_hill_climbing_maxp():
    from HillClimbing import GenerarGraficasMaxP
    print("\nEjecutando Hill Climbing Máxima Pendiente...")
    GenerarGraficasMaxP(matriz_distancias)
    print("\nGráficos generados en /resultados/HillClimbingMaxP")

def ejecutar_hill_climbing_est():
    from HillClimbing import GenerarGraficasEst
    print("\nEjecutando Hill Climbing Estocástico...")
    GenerarGraficasEst(matriz_distancias)
    print("\nGráficos generados en /resultados/HillClimbingEst")

if __name__ == "__main__":
    menu_principal()
