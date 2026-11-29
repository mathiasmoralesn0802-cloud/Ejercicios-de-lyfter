import csv
def read_games(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(row)
    return rows[1:]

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

def main():
    games = read_games("videojuegos.csv")
    rating = ask_rating()
    rating_games = filter_by_rating(games, rating)
    show_rating_results(rating_games, rating)

main()