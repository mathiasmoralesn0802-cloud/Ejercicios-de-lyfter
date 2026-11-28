# Ejercicio 1 - Combinaciones de tipos de datos 
print('Hola mundo') #string + string
# 'Hola mundo' + 5 
# Error typeError : can only concatenate str (not 'int') to str
print({1,2} +{3,4})
# 'Hola' + {1,2}
# Error typeError : can only concatenate str(not 'list') to str
print(5.5 + 2)          # float + int
print(True + False)     # bool + bool

# Ejercicio 2 - Clasificar edad 
nombre = input('Ingrese su nombre:')
apellido = input('Ingrese su apellido:')
edad = int(input('Ingrese su edad:'))
if edad <=2:
    print('Es un bebe')
elif edad <= 10:
    print('Es un niño')
elif edad <= 12:
    print(' Es un preadolescente')
elif edad <= 17:
    print('es un adolescente')
elif edad <= 30:
    print('es un joven adulto')
else:
    print('es un adulto')

    #Ejercicio 3 - Numero secreto 
import random 
numero_secreto = random.randint(1,10)
numero = 0 
while numero != numero_secreto: 
    numero = int(input('Adivina un numero del 1 al 10:'))
    if numero != numero_secreto: 
        print('Incorrecto, intenta de nuevo')
print('¡Correcto! Adivino el numero')


#Ejercicio 4 - Numero mayor
num1 = int(input('Ingrese el primer numero:'))
num2 = int(input('Ingrese el segundo numero:'))
num3 = int(input('Ingrese el tercer numero:'))
if num1 >= num2 and num1 >= num3:
    print('El numero de mayor es:', num1)
elif num2 >= num1 and num2 >= num3:
    print('El mayor es:', num2)
else:
    print('El mayor es:', num3)

#Ejercicio 5 - Notas del estudiante 
cantidad = int(input('¿Cuantas notas tiene el estudiante?'))
aprobadas = 0 
desaprobadas = 0 
suma_total = 0 
suma_aprobadas = 0 
suma_desaprobadas = 0 
for i in range(cantidad): 
    nota = float(input('ingresa una nota:'))
    suma_total += nota
    if nota >= 70:
        aprobadas += 1 
        suma_aprobados += nota 
    else:
        desaprobados += 1 
        suma_aprobados += nota  
else:
    desaprobadas += 1
    suma_desaprobadas += nota 
    print('notas aprobadas:', aprobadas)
    print('notas desaprobadas:', desaprobadas)
    print('promedio total:', suma_total / cantidad)
    if aprobadas > 0: 
        print('promedio de aprobadas:', suma_aprobadas / aprobadas)
    else:
        print('Promedio de aprobadas: 0')
        if desaprobadas > 0: 
            print('promedio de desaprobadas:', suma_desaprobadas / desaprobadas)
        else:
            print('promedio de desaprobadas: 0')
            



