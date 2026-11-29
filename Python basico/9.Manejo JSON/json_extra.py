import json
#Ejercicio 1
def show_pokemon(pokemons):
    for pokemon in pokemons:
        print("Nombre:", pokemon["name"])
        print("Tipo:", pokemon["type"])
        print("nivel:", pokemon["level"])
        print()

#Ejercicio 2 
def search_pokemons(pokemons):
    pokemon_type = input("Ingrese el tipo de Pokemon:")
    found = False
    print("Los pokemon que existen de ese tipo son:")
    for pokemon in pokemons:
        if pokemon["type"].lower() == pokemon_type.lower():
            print(pokemon["name"])
            found = True
    if not found:
        print("No se encontraron Pokemon de ese tipo")

#Ejercicio 3 
def show_stats(pokemons):
    for pokemon in pokemons:
        print("Nombre:", pokemon["name"])
        print("Ataque:", pokemon["stats"]["attack"])
        print("Defensa:", pokemon["stats"]["defense"])
        print("Velocidad", pokemon["stats"]["speed"])
        print()

#Ejercicio 4 
def average_levels(pokemons):
    totals = {}
    counts = {}
    for pokemon in pokemons:
        pokemon_type = pokemon["type"]
        level = pokemon["level"]
        if pokemon_type not in totals:
            totals[pokemon_type] = 0 
            counts[pokemon_type] = 0
        totals[pokemon_type] += level
        counts[pokemon_type] += 1
    for pokemon_type in totals:
        average = totals[pokemon_type] / counts[pokemon_type]
        print("Tipo:", pokemon_type)
        print("Promedio de nivel:", round(average,1))

def main():
    with open("pokemon.json", "r", encoding="utf-8") as file:
        pokemons = json.load(file)
    print("\nEjercicio 1 ")
    show_pokemon(pokemons)
    print("\nEjercicio 2")
    search_pokemons(pokemons)
    print("\nEjercicio 3")
    show_stats(pokemons)
    print("\nEjercicio 4 ")
    average_levels(pokemons)

main()
    

    

    