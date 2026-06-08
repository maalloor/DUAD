with open("canciones.txt", "r") as file:
  lines = file.readlines()
songs = [line.strip() for line in lines]
songs.sort()
with open("canciones_ordenadas.txt", "w") as file:
  for song in songs:
    file.write(song + "\n")
print("Canciones almacenadas correctamente.")