#Calculadora 
def show_menu():
    print("\nNumero actual:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Borrar resultado")
    print("6. Salir")
def get_number():
    try:
        number = float(input("Ingrese un numero: "))
        return number
    except ValueError:
        print("Error: numero invalido")
        return None
def calculate(current_number, option, number):
    if option == "1":
        return current_number + number

    elif option == "2":
        return current_number - number

    elif option == "3":
        return current_number * number

    elif option == "4":
        if number == 0:
            print("Error: no se puede dividir entre cero")
            return current_number
        else:
            return current_number / number


def main():
    current_number = 0

    while True:
        print("\nNumero actual:", current_number)
        show_menu()

        option = input("Seleccione una opcion: ")

        if option == "5":
            current_number = 0
            print("Resultado borrado")

        elif option == "6":
            print("Calculadora finalizada")
            break

        elif option in ["1", "2", "3", "4"]:
            number = get_number()

            if number is not None:
                current_number = calculate(current_number, option, number)
                print("Resultado actual:", current_number)

        else:
            print("Error: opcion invalida")


main()