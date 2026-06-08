import json
FILE_NAME = "pokemon.json"

def load_pokemons(file_name):
  try:
    with open(file_name, mode='r', encoding='utf-8') as _file:
      return json.load(_file)
  except (FileNotFoundError, json.JSONDecodeError):
    print("****************************************************************")
    print(f"El archivo {FILE_NAME} no existe, se creara un nuevo archivo...")
    print("****************************************************************\n")
    return []

def save_pokemon(file_name, pokemons):
  with open(file_name, mode='w', encoding="utf-8") as _file:
    json.dump(pokemons, _file, indent=2, ensure_ascii=False)

def input_pokemon_name():
  print("\n*** Agregar nuevo Pokemon ***")
  return input("Nombre (en ingles): ").strip()

def input_pokemon():
  level = int(input("Nivel: "))
  types = input("Tipo/s separados por coma: ")
  list_types = [type.strip() for type in types.split(",")]
  print("\n*** Estadisticas base ***")
  print("\n(Utilice valores enteros)\n")
  hp = int(input("HP: "))
  attack = int(input("Ataque: "))
  defense = int(input("Defensa: "))
  sp_attack = int(input("Ataque Especial: "))
  sp_defense = int(input("Defensa Especial: "))
  speed = int(input("Velocidad: "))

  return level, list_types, hp, attack, defense, sp_attack, sp_defense, speed

def build_new_pokemon(name, level,list_types, hp, attack, defense, sp_attack, sp_defense, speed):
  return {
    "name": {
      "english": name
    },
    "level": level,
    "type": list_types,
    "base": {
      "HP": hp,
      "Attack": attack,
      "Defense": defense,
      "Sp. Attack": sp_attack,
      "Sp. Defense": sp_defense,
      "Speed": speed
    }
  }

def pokemon_exists(pokemons, name):
  for pokemon in pokemons:
    if pokemon["name"]["english"].lower() == name.lower():
      return True
  return False

def main_new_pokemon():
  pokemons = load_pokemons(FILE_NAME)
  name = input_pokemon_name()
  if pokemon_exists(pokemons, name):
    print("\n****************************************************************")
    print(f"El pokemon {name} ya existe en el archivo")
    print("****************************************************************\n")
    return;
  data_pokemon = input_pokemon()
  new_pokemon = build_new_pokemon(name, *data_pokemon)
  pokemons.append(new_pokemon)
  save_pokemon(FILE_NAME, pokemons)
  print("\n****************************************************************")
  print(f"El pokemon {name} fue agregado correctamente")
  print("****************************************************************\n")

main_new_pokemon()