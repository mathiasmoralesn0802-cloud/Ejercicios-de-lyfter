#Ejercicio1
def get_name():
    name = input("Ingrese su nomnbre:")
    if name.isdigit():
        raise ValueError("El nombre no puede ser un numero")
    return name
def get_age():
    age = int(input("Ingrese su edad:"))
    return age
def show_greeting(name, age):
    print(f"Hola {name},su edad es {age}")
try:
    name = get_name()
    try:
        age = get_age()
        show_greeting(name,age)
    except ValueError :
        print("El numero no es valido")
except ValueError as error:
    print(error)


#Ejercicio2
def convert_to_int(items):
    print("Resultado")
    for item in items:
        try:
            number = int(item)
            print(item, "convertido a", number)
        except ValueError:
            print("No se pudo convertir el elemento:", item)
my_list = ['4', 'hola', '10', '5.2'] 
convert_to_int(my_list)

#Ejercicio3 
def sum_values(items):
    total = 0
    for item in items:
        try: 
            value = float(item)
            total += value
            print(value, "sumado correctamente")
        except ValueError:
            print("Elemento no es valido:", item)
    print("Total de la suma:", total)
my_list = ['10', 'manzana', '5.5', '3', 'n/a']
sum_values(my_list)

