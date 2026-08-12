"""Se cuenta con un arreglo unidimensional ( Lista ) que contiene temperaturas registradas en grados Celsius en siete ciudades durante el mediodía:
temp_celsius = [0, 20, 37, 40,35,27,45]
Se pide:
a-	Utilizar la función map () en combinación con una función lambda para convertir todas las temperaturas a grados Fahrenheit.
Recuerda la fórmula de conversión:
 
b-	Mostrar el nuevo arreglo unidimensional con las temperaturas ya convertidas a Fahrenheit.
c-	Ordenar las temperaturas de mayor a menor utilizando la función sorted() y mostrar el resultado en el siguiente formato:
Las temperaturas convertidas a grados Fahrenheit son:
--- T1
--- T2
--- T3
--- T4
"""
#prueba de agg comentario

import os 

#funcion para limpiar la pantalla
def limpiar_pantalla():
    os.system('cls')

# Se limpia la terminal antes de mostrar los resultados.
limpiar_pantalla()

# Lista original con las temperaturas en grados Celsius.
temp_celsius = [0, 20, 37, 40, 35, 27, 45]

# map recorre la lista y lambda convierte cada temperatura a Fahrenheit.
temp_fahrenheit = list(map(lambda temperatura: (temperatura * 9 / 5) + 32, temp_celsius))

# Se muestra el nuevo arreglo con las temperaturas convertidas.
print(f"Arreglo de temperaturas en Fahrenheit: {temp_fahrenheit}")

# sorted ordena las temperaturas de mayor a menor.
temp_ordenadas = sorted(temp_fahrenheit, reverse=True)

# se imprime el titulo
print("\nLas temperaturas convertidas a grados Fahrenheit son:")

# se muestra el ciclo que imprime las temperaturas ordenadas de mayor a menor
for temperatura in temp_ordenadas:
    print(f"--- {temperatura} °F")
    
