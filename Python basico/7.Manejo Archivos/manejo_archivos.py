with open("canciones.txt", "r", encoding="utf-8") as  file:
    songs = file.readlines()
songs.sort(key=str.lower)
with open("canciones_ordenadas.txt", "w", encoding="utf-8") as file:
    file.writelines(songs)
print("Las canciones fueron ordenadas correctamente.")