import os

def menu_principal():
    while True:
        print("\n--- Menú Principal ---")
        print("1. Simulated Annealing")
        print("2. Hill Climbing (Pendiente de Implementación)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            menu_simulated_annealing()
        elif opcion == "2":
            print("\nHill Climbing aún no está implementado.")
        elif opcion == "3":
            print("\nSaliendo del programa...")
            break
        else:
            print("\nOpción no válida. Intente de nuevo.")

def menu_simulated_annealing():
    while True:
        print("\n--- Simulated Annealing ---")
        print("1. SimAnn")
        print("2. SimAnnLineal")
        print("3. SimAnnCauchy")
        print("4. SimAnnParametros")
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

def ejecutar_simann():
    from SimAnn import GenerarGraficas
    print("\nEjecutando SimAnn...")
    GenerarGraficas()
    print("\nGráficos generados en /resultados/SimAnn")

def ejecutar_simann_lineal():
    from SimAnnLineal import GenerarGraficas
    print("\nEjecutando SimAnnLineal...")
    GenerarGraficas()
    print("\nGráficos generados en /resultados/SimAnnLineal")

def ejecutar_simann_cauchy():
    from SimAnnCauchy import GenerarGraficas
    print("\nEjecutando SimAnnCauchy...")
    GenerarGraficas()
    print("\nGráficos generados en /resultados/SimAnnCauchy")

def ejecutar_simann_parametros():
    from SimAnnParametros import GenerarGraficas
    print("\nEjecutando SimAnnParametros...")
    GenerarGraficas()
    print("\nGráficos generados en /resultados/SimAnnParam")

if __name__ == "__main__":
    menu_principal()
