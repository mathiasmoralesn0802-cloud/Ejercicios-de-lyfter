import csv

def read_games(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(row)
    return rows[1:]

# Exercise 1
def show_games(games):
    for game in games:
        print("Nombre:", game[0])
        print("Género:", game[1])
        print("Desarrollador:", game[2])
        print("Clasificación:", game[3])
        print()

# Exercise 2
def ask_rating():
    rating = input("Ingrese una clasificación ESRB: ")
    return rating.upper()

def filter_by_rating(games, rating):
    found_games = []
    for game in games:
        if game[3].upper() == rating:
            found_games.append(game)
    return found_games

def show_rating_results(found_games, rating):
    print(f"\nVideojuegos con clasificación {rating}:")
    if len(found_games) == 0:
        print("No hay videojuegos con esa clasificación")
    for game in found_games:
        print("-", game[0])
# Exercise 3
def count_genres(games):
    counts = {}
    for game in games:
        genre = game[1]
        if genre in counts:
            counts[genre] += 1
        else:
            counts[genre] = 1
    return counts

def show_genres(counts):
    print("Géneros encontrados:")
    for genre in sorted(counts):
        print(f"{genre}: {counts[genre]}")

# Exercise 4
def ask_developer():
    developer = input("Ingrese el nombre de un desarrollador: ")
    return developer

def filter_by_developer(games, developer):
    found_games = []
    for game in games:
        if game[2].lower() == developer.lower():
            found_games.append(game)
    return found_games


def show_developer_results(found_games, developer):
    print(f"\nVideojuegos desarrollados por {developer}:")
    if len(found_games) == 0:
        print("No hay videojuegos de ese desarrollador")
    for game in found_games:
        print(f"- {game[0]} (Clasificación: {game[3]}, Género: {game[1]})")


def main():
    games = read_games("videojuegos.csv")

    print("--- Ejercicio 1 ---")
    show_games(games)

    print("--- Ejercicio 2 ---")
    rating = ask_rating()
    rating_games = filter_by_rating(games, rating)
    show_rating_results(rating_games, rating)

    print("\n--- Ejercicio 3 ---")
    counts = count_genres(games)
    show_genres(counts)

    print("\n--- Ejercicio 4 ---")
    developer = ask_developer()
    developer_games = filter_by_developer(games, developer)
    show_developer_results(developer_games, developer)

main()