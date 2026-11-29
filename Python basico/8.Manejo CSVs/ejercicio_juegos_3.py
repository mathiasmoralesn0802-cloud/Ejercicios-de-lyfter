import csv
def read_games(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            rows.append(row)
    return rows[1:]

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

def main():
    games = read_games("videojuegos.csv")
    counts = count_genres(games)
    show_genres(counts)

main()