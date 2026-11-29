numero_actual = 0
while True:
    print("/Numero actual:", numero_actual)
    print("1. suma")
    print("2. resta")
    print("3. multiplicacion")
    print("4. division")
    print("5. borrar resultado")
    print("6. salir")
    opcion = input("Seleccione una opcion:")
    if opcion == "5": 
        numero_actual = 0 
        print("Resultado borrado")
    elif opcion == "6":
        print("Calculadora finalizada")
        break
    if opcion in ["1", "2", "3", "4"]:
        try:
            numero = float(input("Ingrese un numero:"))
            if opcion == "1":
                numero_actual += numero
            elif opcion == "2" : 
                numero_actual -= numero
            elif opcion == "3":
                numero_actual *= numero
            elif opcion == "4":
                if numero == 0 : 
                    print("Error:no se puede dividir entre cero") 
                else:
                    numero_actual /= numero
            print("Resultado actual:", numero_actual)
        except ValueError:
            print("Error: Deber ingresar un numero valido")
    else:
        print("Error: opcion invalida")
