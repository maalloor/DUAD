def ask_number(message):
  while True:
    number = input(message)
    try:
      return float(number)
    except ValueError:
      print("Error! Ingrese un numero valido.")

def menu():
  print("\n***** CALCULADORA *****")
  print("1. Suma")
  print("2. Resta")
  print("3. Multiplicación")
  print("4. División")
  print("5. Borrar resultado")
  print("6. Salir")

def add(number):
  num = ask_number("Ingrese el numero a sumar: ")
  return number + num

def subtract(number):
  num = ask_number("Ingrese el numero a restar: ")
  return number - num

def multiply(number):
  num = ask_number("Ingrese el numero a multiplicar: ")
  return number * num

def divide(number):
  num = ask_number("Ingrese el numero a dividir: ")
  if num == 0:
    print("Error! No se puede dividir entre 0.")
    return number
  return number / num

def drop_result():
  print("Resultado borrado.")
  return 0.0

def main():
  current_number = 0.0
  while True:
    print(f"\nNumero actual: {current_number}")
    menu()
    option = input("Seleccione una opcion: ")

    if option == "1":
      current_number = add(current_number)
    elif option == "2":
      current_number = subtract(current_number)
    elif option == "3":
      current_number = multiply(current_number)
    elif option == "4":
      current_number = divide(current_number)
    elif option == "5":
      current_number = drop_result()
    elif option == "6":
      print("Cerrando la calculadora...")
      break
    else:
      print("Error! Opcion invalida. Seleccione una opcion del 1 al 6.")
main()