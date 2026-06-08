#Ejercicio 1
list1 = ["Hola", "Manuel", "vivo", "Wisconsin"]
list2 = ["soy", "y", "en", ", Estados Unidos"]

for i in range(len(list1)):
  print(list1[i], list2[i])

#EJERCICIO 2
my_string = "Hola, mi nombres es Manuel y tengo 25 años"
for i in range(len(my_string) -1, -1, -1):
  print(my_string[i])

#EJERCICIO 3
my_list = [1, 2, 3, 4, 5]
my_list[0], my_list[-1] = my_list[-1], my_list[0]

print(my_list)

# EJERCICIO 4
my_list = [15, 20, 41, 36, 3, 9, 27, 12]
my_peer_list = []
for num in my_list:
  if num % 2 == 0:
    my_peer_list.append(num)
print(my_peer_list)

# EJERCICIO 5
numbers = []
for i in range(10):
  num = int(input(f"Ingrese el número {i+1}: "))
  numbers.append(num)

print(numbers,". El mas alto fue: ", max(numbers))
