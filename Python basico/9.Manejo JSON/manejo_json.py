import json

def load_pokemon():
    with open("pokemon.json", "r", encoding="utf-8") as file:
        return  json.load(file)
    
def create_pokemon() :
    name = input("Nombre del Pokemon: ")
    pokemon_type = input("Tipo del Pokemon: ")
    level = int(input("Nivel del Pokemon: "))
    skill = input("Habilidad del Pokemon: ")

    hp = int(input("HP: "))
    attack = int(input("Ataque: "))
    defense = int(input("Defensa: "))
    sp_attack = int(input("Ataque especial: "))
    sp_defense = int(input("Defensa especial: "))
    speed = int(input("Velocidad: "))

    new_pokemon = {
        "name": name,
        "type": pokemon_type,
        "level": level,
        "skills": [skill],
        "stats": {
            "hp": hp,
            "attack": attack,
            "defense": defense,
            "sp_attack": sp_attack,
            "sp_defense": sp_defense,
            "speed": speed
        }
    }

    return new_pokemon

def save_pokemon(pokemons):

    with open("pokemon.json", "w", encoding="utf-8") as file:
        json.dump(pokemons, file, indent=4, ensure_ascii=False)

def add_pokemon():
    pokemons = load_pokemon()
    new_pokemon = create_pokemon()
    pokemons.append(new_pokemon)
    save_pokemon(pokemons)
    print("Pokemon agregado correctamente")

def main():
    add_pokemon()
main()