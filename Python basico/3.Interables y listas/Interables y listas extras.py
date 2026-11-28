# Ejercicio 1
my_list = [4, 2, 7, 2, 8, 2, 1]
number = int(input("Ingrese un numero: "))
contador = 0
for numero in my_list:
    if numero == number:
        contador += 1
print("El numero", number, "aparece", contador, "veces en la lista.")

#Ejercicio2
my_list = [3, 6, 9, -2, 4]
todos_positivos = True 
for numero in my_list: 
    if numero <= 0: 
        todos_positivos = False
        break
if todos_positivos:
    print("Todos los numeros son positivos")
else: 
    print("Hay al menos un numero negativo o cero")

#Ejercicio3
my_list = [9, 4, 7, 1, 5]
menor = my_list[0]
for numero in my_list:
    if numero < menor:
        menor = numero
print("El menor valor es", menor) 

#Ejercicio4
my_list = [10, 20, 30, 40, 50]
suma = 0 
for numero in my_list: 
    suma += numero
promedio = suma / len(my_list)
nueva_lista = []
for numero in my_list:
    if numero > promedio:
        nueva_lista.append(numero)
print("Promedio", promedio)
print("Nueva lista:", nueva_lista)

#Ejercicio5
palabras = []
nueva_lista = []
for i in range(5):
    palabra = input("Ingrese una palabra:")
    palabras.append(palabra)

for palabra in palabras:
    if len(palabra) > 4:
        nueva_lista.append(palabra)
        
print("Nueva lista:", nueva_lista)
