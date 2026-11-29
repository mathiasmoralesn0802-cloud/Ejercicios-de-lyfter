import csv


def get_game():
    name = input("Nombre: ")
    genre = input("Género: ")
    developer = input("Desarrollador: ")
    rating = input("Clasificación ESRB: ")
    game = {
        "nombre": name,
        "genero": genre,
        "desarrollador": developer,
        "clasificacion": rating,
    }
    return game


def get_games():
    amount = int(input("¿Cuántos videojuegos desea ingresar? "))
    games = []
    for i in range(amount):
        print(f"\nVideojuego {i + 1}")
        games.append(get_game())
    return games


def save_games(file_name, games, separator):
    headers = ["nombre", "genero", "desarrollador", "clasificacion"]
    with open(file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers, delimiter=separator)
        writer.writeheader()
        writer.writerows(games)


def main():
    games = get_games()
    # Exercise 1: comma separated
    save_games("videojuegos.csv", games, ",")
    # Exercise 2: tab separated
    save_games("videojuegos_tabs.csv", games, "\t")
    print("\nVideojuegos guardados correctamente")


main()