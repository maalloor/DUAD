import csv

def save_videogames():
  file_name = "videojuegos.tsv"
  quantity = int(input("Cuantos videojuegos deseas ingresar?: "))

  with open(file_name, mode='w', newline='', encoding='utf-8') as _file:
    writer = csv.writer(_file, delimiter='\t')
    writer.writerow(['Nombre', 'Genero','Desarrollador','Clasificacion ESRB'])

    for index in range(quantity):
      print(f"\nVideojuego N_{index+1}")
      name = input("Nombre: ")
      gender = input("Genero: ")
      developer = input("Desarrollador: ")
      classification = input("Clasificacion ESRB: ")

      writer.writerow([name, gender, developer, classification])
  print(f"\nDatos almacenados correctamente en {file_name}!")
save_videogames()