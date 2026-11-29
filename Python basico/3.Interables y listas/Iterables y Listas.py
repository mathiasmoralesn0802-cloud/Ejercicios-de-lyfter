# EJERCICIO 1
# Imprimir dos listas al mismo tiempo

first_list = ['Hay', 'en', 'que', 'iteracion', 'indices', 'muy']
second_list = ['casos', 'los', 'la', 'por', 'es', 'util']

print("EJERCICIO 1")

for i, palabra in enumerate(first_list):
    print(palabra, second_list[i])


# EJERCICIO 2
# Imprimir un texto de derecha a izquierda

print("\nEJERCICIO 2")

my_string = "Pizza con piña"

for i in range(len(my_string) - 1, -1, -1):
    print(my_string[i])


# EJERCICIO 3
# Intercambiar el primer y último elemento

print("\nEJERCICIO 3")

my_list = [4, 3, 6, 1, 7]

if my_list:
    my_list[0], my_list[-1] = my_list[-1], my_list[0]

print(my_list)


# EJERCICIO 4
# Eliminar los números impares

print("\nEJERCICIO 4")

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for i in range(len(my_list) - 1, -1, -1):
    if my_list[i] % 2 != 0:
        my_list.pop(i)

print(my_list)


# EJERCICIO 5
# Pedir 10 números y encontrar el mayor

print("\nEJERCICIO 5")

numeros = []

for i in range(10):
    numero = int(input("Ingrese un número: "))
    numeros.append(numero)

mayor = numeros[0]

for numero in numeros:
    if numero > mayor:
        mayor = numero

print("Números ingresados:", numeros)
print("El número más alto fue:", mayor)