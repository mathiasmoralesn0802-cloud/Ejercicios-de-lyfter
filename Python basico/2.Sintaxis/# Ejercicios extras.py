# Ejercicio 1 
price = float(input("Ingrese el precio del producto: "))
if price < 100:
    discount = price * 0.02
else :
    discount = price * 0.10 
final_price = price - discount
print( " Precio final: ", final_price)

#Ejercicio 2 
seconds = int(input(" Ingrese un tiempo en segundos "))
if seconds < 600: 
    print(600 - seconds)
elif seconds == 600:
    print("Igual")
else:
    print("Mayor")
    
#Ejercicio 3
number = int(input("Ingrese un numero: ")) 
total = 0 
for i in range (1, number + 1): 
    total += i 
print("La suma es: ", total)

    #Ejercicio #4
number1 = int(input(" Igrese el primer numero: "))
number2 = int(input("Ingrese el segundo numero: "))
number3 = int(input("Ingrese el tercer numero: "))
if number1 == 30 or number2 == 30 or number3 == 30 or number1 + number2 + number3 == 30:
    print("Correct")
else: 
    print("Incorrect")

#Ejercicio 5 
celsius = float(input("Ingrese la temperatura en Celsius:"))
fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15
print("Fahrenheit:", fahrenheit)
print("Kelvin :", kelvin)

#Ejercicio 6 
number = int(input("Ingrese un numero para la tabla:"))
for i in range(1, 13):
    print(number, "x", i, "=", number * i)


