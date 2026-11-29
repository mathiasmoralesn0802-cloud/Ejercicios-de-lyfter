# Ejercicio 1
def read_lines(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()
    return lines

def join_lines(lines):
    text = ""
    for line in lines:
        text += line.strip() + " "
    return text.strip()

def write_text(file_name, text):
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(text)

def main():
    lines = read_lines("texto.txt")
    text = join_lines(lines)
    write_text("texto_unido.txt", text)
    print("Ejercicio 1 completado")
main()

#Ejercicio 2
def count_words():
    with open ("texto.txt" , "r" , encoding="utf-8") as file:
        text = file.read()
    words = text.split()
    total = len(words)
    print("Este archivo contiene", total ,"palabras")

#Ejercicio 3
def uppercase_words():
    with open("texto.txt", "r", encoding= "utf-8") as file:
        lines = file.readlines()
    with open("texto_mayusculas.txt", "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line.upper())
    print("Ejercicio 3 completado")

#Ejercicio 4 
def add_text():
    text = input("Ingrese una linea de texto:")
    with open("registros.txt", "a", encoding="utf-8") as file:
        file.write(text + "\n")
    print("El texto se agrego correctamente")

def main():
    join_lines()
    count_words()
    uppercase_words()
    add_text()
main()

