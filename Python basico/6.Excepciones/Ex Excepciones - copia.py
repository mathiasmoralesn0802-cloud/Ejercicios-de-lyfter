try : 
    name = input("Ingrese su nombre: ")
    if name.isdigit():
        raise ValueError("El nombre no puede ser un numero")
    try:
        age = int(input("Ingrese su edad:"))
        print(f"Hola {name}, su edad es {age}")
    except ValueError:
        print("El numero no es valido")
except ValueError as error:
    print(error)
    