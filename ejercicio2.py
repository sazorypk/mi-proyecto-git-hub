"""Se cuenta con un arreglo unidimensional de tuplas (Lista de Tuplas), donde cada tupla representa el nombre de una ciudad y su temperatura registrada en grados fahrenheit durante el mediodía:
Temp_Fahrenheit= [ ("envigado", 78.8 ), ("Itagüí", 57.2),  ("la estrella", 86),  ("caldas", 53.6) ]
Se pide:
a-	Utilizar la función map() con una función lambda para convertir las temperaturas de cada ciudad de grados Fahrenheit a grados Celsius.
La nueva estructura debe mantener el nombre de la ciudad y su temperatura en Celsius.



Ejemplo de salida esperada (lista de tuplas):
[("Envigado", 32.0), ("Itagüí", 68.0), ...]
b-	Mostrar el nuevo arreglo unidimensional con las temperaturas convertidas.
c-	Ordenar las ciudades de mayor a menor temperatura en Fahrenheit utilizando sorted() con lambda.
d-	Mostrar el resultado final con el siguiente formato:
Temperaturas en Celsius (ordenadas de mayor a menor):
--- Caldas: 212.0 °C
--- La Estrella: 98.6 °C
--- Itagüí: 68.0 °C
--- Envigado: 32.0 °C
"""

import os


# Función para limpiar la pantalla.
def limpiar_pantalla():
    os.system("cls")


# Se limpia la terminal antes de mostrar los resultados.
limpiar_pantalla()


# Lista con las ciudades y sus temperaturas en Fahrenheit.
Temp_Fahrenheit = [
    ("envigado", 78.8),
    ("Itagüí", 57.2),
    ("la estrella", 86),
    ("caldas", 53.6)
]


# Se convierten las temperaturas de Fahrenheit a Celsius 
temp_celsius = list(map(lambda ciudad: (ciudad[0].title(),round((ciudad[1] - 32) * 5 / 9, 1)),Temp_Fahrenheit))


# Se muestra el nuevo arreglo de temperaturas en Celsius.
print(f"Temperaturas convertidas a Celsius: {temp_celsius}")


# Se ordenan las ciudades de mayor a menor temperatura en Celsius.
temp_ordenadas = sorted(temp_celsius,key=lambda ciudad: ciudad[1],reverse=True)


# Se muestra el resultado final.
print("\nTemperaturas en Celsius (ordenadas de mayor a menor):")

for ciudad, temperatura_celsius in temp_ordenadas:
    print(f"--- {ciudad}: {temperatura_celsius} °C")