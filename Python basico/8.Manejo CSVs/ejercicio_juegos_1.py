import csv
def read_games(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(row)
    return rows[1:]
def show_games(games):
    for game in games:
        print("Nombre:", game[0])
        print("Género:", game[1])
        print("Desarrollador:", game[2])
        print("Clasificación:", game[3])
        print()
def main():
    games = read_games("videojuegos.csv")
    show_games(games)

main()