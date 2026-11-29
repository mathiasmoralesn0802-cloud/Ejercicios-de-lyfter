# EJERCICIO 1


print("1. string + string")
print("Hola " + "Mundo")

print("\n2. string + int")
# print("Hola" + 5)
# Error: TypeError: can only concatenate str (not "int") to str

print("\n3. int + string")
# print(5 + "Hola")
# Error: TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("\n4. list + list")
print([1, 2] + [3, 4])

print("\n5. string + list")
# print("Hola" + [1, 2])
# Error: TypeError: can only concatenate str (not "list") to str

print("\n6. float + int")
print(5.5 + 2)

print("\n7. bool + bool")
print(True + False)


# ===========================
# EJERCICIO 2
# ===========================

print("\n--- EJERCICIO 2 ---")

first_name = input("Ingrese su nombre: ")
last_name = input("Ingrese su apellido: ")
age = int(input("Ingrese su edad: "))

print("Nombre:", first_name, last_name)

if age <= 2:
    print("Es un bebé")
elif age <= 10:
    print("Es un niño")
elif age <= 12:
    print("Es un preadolescente")
elif age <= 17:
    print("Es un adolescente")
elif age <= 30:
    print("Es un adulto joven")
elif age <= 64:
    print("Es un adulto")
else:
    print("Es un adulto mayor")


# ===========================
# EJERCICIO 3
# ===========================

import random

print("\n--- EJERCICIO 3 ---")

secret_number = random.randint(1, 10)

user_guess = 0

while user_guess != secret_number:

    user_guess = int(input("Adivine el número del 1 al 10: "))

    if user_guess < secret_number:
        print("El número es mayor.")

    elif user_guess > secret_number:
        print("El número es menor.")

print("¡Felicidades! Adivinó el número.")


# ===========================
# EJERCICIO 4
# ===========================

print("\n--- EJERCICIO 4 ---")

number1 = float(input("Ingrese el primer número: "))
number2 = float(input("Ingrese el segundo número: "))
number3 = float(input("Ingrese el tercer número: "))

if number1 >= number2 and number1 >= number3:
    print("El mayor es:", number1)

elif number2 >= number1 and number2 >= number3:
    print("El mayor es:", number2)

else:
    print("El mayor es:", number3)


# ===========================
# EJERCICIO 5
# ===========================

print("\n--- EJERCICIO 5 ---")

quantity = int(input("¿Cuántas notas desea ingresar?: "))

approved = 0
failed = 0

total_sum = 0
approved_sum = 0
failed_sum = 0

for i in range(quantity):

    grade = float(input("Ingrese la nota: "))

    total_sum += grade

    if grade >= 70:
        approved += 1
        approved_sum += grade

    else:
        failed += 1
        failed_sum += grade

print("\nRESULTADOS")

print("Notas aprobadas:", approved)
print("Notas desaprobadas:", failed)

average_total = total_sum / quantity
print("Promedio de todas:", average_total)

if approved > 0:
    average_approved = approved_sum / approved
    print("Promedio de aprobadas:", average_approved)
else:
    print("Promedio de aprobadas: 0")

if failed > 0:
    average_failed = failed_sum / failed
    print("Promedio de desaprobadas:", average_failed)
else:
    print("Promedio de desaprobadas: 0")