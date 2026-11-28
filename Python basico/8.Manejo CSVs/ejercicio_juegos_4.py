import csv
def read_games(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(row)
    return rows[1:]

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
    developer = ask_developer()
    developer_games = filter_by_developer(games, developer)
    show_developer_results(developer_games, developer)

main()