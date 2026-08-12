"""Desarrolla un programa en Python que permita realizar operaciones entre matrices (arreglos bidimensionales) de números enteros, utilizando un menú interactivo, y organizando el código mediante funciones.

MENU DEL PROGRAMA:
1. Llenar la Matriz A manualmente desde el teclado.
2. Llenar la Matriz B manualmente desde el teclado.
3. Calcular la Matriz C como la suma de A + B.
4. Calcular la Matriz D como la resta de B - A.
5. Mostrar una de las matrices (A, B, C o D).
6. Salir del programa.

 Tenga en cuenta:
•	El tamaño de las matrices (filas y columnas) debe ser definido por el usuario al momento de ingresarlas.
•	Los datos deben ser capturados desde el teclado utilizando input () y validando las entradas mediante estructuras como while True y bloques try/except.
•	El estudiante debe modularizar su código implementando funciones para:
o	Ingresar matrices
o	Realizar operaciones entre matrices (suma y resta)
o	Mostrar matrices
•	El programa debe ejecutarse de forma continua hasta que el usuario seleccione la opción 6 (Salir).
"""

import os


# Función para limpiar la pantalla.
def limpiar_pantalla():
    os.system("cls")


# Función que solicita un número entero positivo para las dimensiones.
def pedir_dimension(mensaje):
    while True:
        try:
            dimension = int(input(mensaje))

            if dimension > 0:
                return dimension

            print("La dimensión debe ser mayor que cero.")

        except ValueError:
            print("Entrada inválida. Debe escribir un número entero.")


# Función para ingresar una matriz manualmente desde el teclado.
def ingresar_matriz(nombre):
    limpiar_pantalla()

    print(f"LLENAR MATRIZ {nombre}\n")

    filas = pedir_dimension("Ingrese la cantidad de filas: ")
    columnas = pedir_dimension("Ingrese la cantidad de columnas: ")

    matriz = []

    for fila in range(filas):
        nueva_fila = []

        for columna in range(columnas):
            while True:
                try:
                    numero = int(
                        input(f"Valor [{fila + 1}][{columna + 1}]: ")
                    )

                    nueva_fila.append(numero)
                    break

                except ValueError:
                    print("Entrada inválida. Debe escribir un número entero.")

        matriz.append(nueva_fila)

    return matriz


# Función que comprueba si dos matrices tienen el mismo tamaño.
def tienen_mismo_tamano(matriz_a, matriz_b):
    mismas_filas = len(matriz_a) == len(matriz_b)
    mismas_columnas = len(matriz_a[0]) == len(matriz_b[0])

    return mismas_filas and mismas_columnas


# Función para sumar las matrices A y B.
def sumar_matrices(matriz_a, matriz_b):
    matriz_resultado = []

    for fila in range(len(matriz_a)):
        nueva_fila = []

        for columna in range(len(matriz_a[0])):
            suma = matriz_a[fila][columna] + matriz_b[fila][columna]
            nueva_fila.append(suma)

        matriz_resultado.append(nueva_fila)

    return matriz_resultado


# Función para calcular la resta B - A.
def restar_matrices(matriz_b, matriz_a):
    matriz_resultado = []

    for fila in range(len(matriz_a)):
        nueva_fila = []

        for columna in range(len(matriz_a[0])):
            resta = matriz_b[fila][columna] - matriz_a[fila][columna]
            nueva_fila.append(resta)

        matriz_resultado.append(nueva_fila)

    return matriz_resultado


# Función para mostrar una matriz en pantalla.
def mostrar_matriz(matriz, nombre):
    limpiar_pantalla()

    print(f"MATRIZ {nombre}\n")

    for fila in matriz:
        for numero in fila:
            print(f"{numero:8}", end="")

        print()


# Función para pausar el programa.
def pausar():
    input("\nPresione Enter para continuar...")


# Función principal que controla el menú.
def menu():
    matriz_a = None
    matriz_b = None
    matriz_c = None
    matriz_d = None

    while True:
        limpiar_pantalla()

        print("MENÚ DEL PROGRAMA")
        print("1. Llenar la Matriz A manualmente desde el teclado.")
        print("2. Llenar la Matriz B manualmente desde el teclado.")
        print("3. Calcular la Matriz C como la suma de A + B.")
        print("4. Calcular la Matriz D como la resta de B - A.")
        print("5. Mostrar una de las matrices (A, B, C o D).")
        print("6. Salir del programa.")

        try:
            opcion = int(input("\nSeleccione una opción: "))

        except ValueError:
            print("\nOpción inválida. Debe escribir un número del 1 al 6.")
            pausar()
            continue

        if opcion == 1:
            matriz_a = ingresar_matriz("A")
            matriz_c = None
            matriz_d = None

            print("\nLa Matriz A fue guardada correctamente.")
            pausar()

        elif opcion == 2:
            matriz_b = ingresar_matriz("B")
            matriz_c = None
            matriz_d = None

            print("\nLa Matriz B fue guardada correctamente.")
            pausar()

        elif opcion == 3:
            limpiar_pantalla()

            if matriz_a is None or matriz_b is None:
                print("Primero debe llenar las matrices A y B.")

            elif not tienen_mismo_tamano(matriz_a, matriz_b):
                print("Las matrices A y B deben tener el mismo tamaño.")

            else:
                matriz_c = sumar_matrices(matriz_a, matriz_b)
                print("La Matriz C fue calculada correctamente.")

            pausar()

        elif opcion == 4:
            limpiar_pantalla()

            if matriz_a is None or matriz_b is None:
                print("Primero debe llenar las matrices A y B.")

            elif not tienen_mismo_tamano(matriz_a, matriz_b):
                print("Las matrices A y B deben tener el mismo tamaño.")

            else:
                matriz_d = restar_matrices(matriz_b, matriz_a)
                print("La Matriz D fue calculada correctamente.")

            pausar()

        elif opcion == 5:
            limpiar_pantalla()

            nombre = input(
                "¿Qué matriz desea mostrar? (A, B, C o D): "
            ).strip().upper()

            matrices = {
                "A": matriz_a,
                "B": matriz_b,
                "C": matriz_c,
                "D": matriz_d
            }

            if nombre not in matrices:
                print("\nDebe seleccionar A, B, C o D.")

            elif matrices[nombre] is None:
                print(
                    f"\nLa Matriz {nombre} todavía no ha sido "
                    "ingresada o calculada."
                )

            else:
                mostrar_matriz(matrices[nombre], nombre)

            pausar()

        elif opcion == 6:
            limpiar_pantalla()
            print("Programa finalizado.")
            break

        else:
            print("\nOpción inválida. Debe elegir un número del 1 al 6.")
            pausar()


# Se llama al menu
menu()


    
