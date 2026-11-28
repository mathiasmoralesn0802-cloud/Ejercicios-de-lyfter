# Ejercicio 1

def first_function():
    print("Hola, estoy aprendiendo Python")
    second_function()

def second_function():
    print("Quiero ser un gran programador")

first_function()


# Ejercicio 2 - Scope

def show_local():
    local_number = 10
    print("Dentro de la funcion:", local_number)

show_local()

try:
    print("Fuera de la funcion:", local_number)
except NameError:
    print("Error: la variable local no existe fuera de la funcion")


global_number = 20

def change_without_global():
    global_number = 50
    print("Dentro sin global:", global_number)

print("Antes sin global:", global_number)
change_without_global()
print("Despues sin global:", global_number)


def change_with_global():
    global global_number
    global_number = 50
    print("Dentro con global:", global_number)

change_with_global()
print("Despues con global:", global_number)


# Ejercicio 3 - Sumar numeros

def sum_numbers(numbers):
    total = 0

    for number in numbers:
        total += number

    return total

numbers = [4, 6, 2, 29]
result = sum_numbers(numbers)

print("Suma:", result)


# Ejercicio 4 - Invertir texto

def reverse_text(text):
    reversed_text = ""

    for index in range(len(text) - 1, -1, -1):
        reversed_text += text[index]

    return reversed_text

message = "Hola mundo"
result = reverse_text(message)

print("Texto invertido:", result)


# Ejercicio 5 - Mayusculas y minusculas

def count_letters(text):
    uppercase = 0
    lowercase = 0

    for letter in text:
        if letter.isupper():
            uppercase += 1
        elif letter.islower():
            lowercase += 1

    print("Mayusculas:", uppercase)
    print("Minusculas:", lowercase)

count_letters("I love Nación Sushi")


# Ejercicio 6 - Ordenar palabras

def sort_words(text):
    words = text.split("-")
    words.sort()
    result = "-".join(words)

    return result

message = "python-variable-funcion-computadora-monitor"
result = sort_words(message)

print("Ordenado:", result)


# Ejercicio 7 - Numeros primos

def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, number):
        if number % divisor == 0:
            return False

    return True


def get_primes(numbers):
    primes = []

    for number in numbers:
        if is_prime(number):
            primes.append(number)

    return primes


numbers = [1, 4, 6, 7, 13, 9, 67]
result = get_primes(numbers)

print("Primos:", result)