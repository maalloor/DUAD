# EJERCICIO 1
def second_function():
  print("Soy Manuel Loor")

def first_function():
  print("Hola Mundo")
  second_function()

first_function()

# EJERCICIO 2

# Scope Local
def my_function():
  y = 20
  print("Aqui se encuentra: ", y)

my_function()

# print("Aqui se encuentra: ",y)
# 'y' no es alcanzable desde este punto, ya que es una variable local a la función my_function()

# Scope Global
quantity = 100
def change_function():
  global quantity
  quantity = quantity + 10
  print("Cantidad dentro de la funcion: ", quantity)
change_function()
print("Cantidad fuera de la funcion: ", quantity)

# EJERCICIO 3
def sum_numbers(numbers):
  sum = 0
  for num in numbers:
    sum += num
  return sum

list = [10,20,30,40,50]
result = sum_numbers(list)
print("La suma de los numeros es: ", result)

# EJERCICIO 4
def invert_string(string):
  return string[::-1]

new_string = invert_string("Hola, soy Manuel Loor")
print(new_string)

# EJERCICIO 5
def upper_lowe_case_counter(string):
  upper_case_count = 0
  lower_case_count = 0
  for char in string:
    if char.isupper():
      upper_case_count += 1
    elif char.islower():
      lower_case_count += 1
  return upper_case_count, lower_case_count

upper, lower = upper_lowe_case_counter("Hola, soy Manuel Loor")
print("Cantidad de mayusculas: ", upper)
print("Cantidad de minusculas: ", lower)

# EJERCICIO 6
def order_string(string):
  words = string.split("-")
  words.sort()
  result = "-".join(words)
  return result

string = "Manuel-Loor-Funciones-Python"
print("La cadena ordenada alfabaticamente es: ", order_string(string))

# EJERCICIO 7
def is_prime_number(num):
  if num < 2:
    return False
  for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
      return False
  return True

def get_prime_numbers(list):
  prime_numbers = []
  for num in list:
    if is_prime_number(num):
      prime_numbers.append(num)
  return prime_numbers

numbers = [8, 4, 6, 2, 13, 9, 67]
prime_numbers = get_prime_numbers(numbers)
print("Los numeros primos son: ", prime_numbers)