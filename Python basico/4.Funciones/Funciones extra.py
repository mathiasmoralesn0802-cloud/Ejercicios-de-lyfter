def contar_caracter(texto, caracter):
    contador = 0 
    for letra in texto : 
        if letra == caracter : 
            contador += 1 
    return contador 
texto = " programacion " 
caracter = input("Ingrese el caracter que desea buscar: ")
resultado = contar_caracter(texto, caracter)
print("Se ha encontrado", resultado, "veces el caracter")

#Ejercicio 2 
def palabras_largas(texto, n):
    nueva_lista = []
    for palabra in palabras: 
        if len(palabra) > n:
            nueva_lista.append(palabra)
    return nueva_lista
palabras = ["cielo", "sol", "maravilloso", "dia",]
n = int(input("Ingrese el numero de letras miniminas en la palabra:"))
resultado = palabras_largas(palabras, n)
print(resultado)

#Ejercicio 3 
def contar_vocales(texto):
    contador = 0 
    for letra in texto :
        if letra.lower() in ["a", "e", "i", "o", "u"]: 
            contador += 1 
    return contador 
texto = "Hola mundo"
resultado = contar_vocales(texto)
print(resultado)

