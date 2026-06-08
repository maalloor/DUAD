# EJERCICIO 1
message = "Hola"
num_int = 10
num_float = 10.5
variable = True
list = [1, 2, 3, 4]

print(message+message)
print(message+num_int)
print(num_int+message)
print(list+list)
print(message+list)
print(num_float+num_int)
print(variable+False)

# EJERCICIO 2
name = input("Ingrese su nombre: ")
last_name = input("Ingrese su apellido: ")
age = int(input("Ingrese su edad: "))

if age < 0:
    message = "edad no válida"
elif age <= 2:
    message = "bebé"
elif age <= 10:
    message = "niño"
elif age <= 12:
    message = "preadolescente"
elif age <= 17:
    message = "adolescente"
elif age <= 29:
    message = "adulto joven"
elif age <= 59:
    message = "adulto"
else:
    message = "adulto mayor"

print(f"Buen dia, {name} {last_name}. Tu tienes {age} años y eres un {message}.")

# EJERCICIO 3
import random

secret_num = random.randint(1, 10)
attempt = 0
print("ADIVINA EL NUMERO")
while attempt != secret_num:
    attempt = int(input("Escoge un número (1 al 10): "))
    if attempt != secret_num:
        print("Incorrecto, intenta otra vez.")

print("Adivinaste!!!")

# EJERCICIO 4
num_1 = float(input("Ingrese el primer número: "))
num_2 = float(input("Ingrese el segundo número: "))
num_3 = float(input("Ingrese el tercer número: "))

if num_1 >= num_2 and num_1 >= num_3:
    greater = num_1
elif num_2 >= num_1 and num_2 >= num_3:
    greater = num_2
else:
    greater = num_3

print("El número mayor es:", greater)

# EJERCICIO 5
n = int(input("Ingrese la cantidad de notas: "))
grades = []
for i in range(n):
    grade = float(input(f"Ingrese la nota {i+1}: "))
    grades.append(grade)

approved = []
disapproved = []

for nota in grades:
    if nota >= 70:
        approved.append(nota)
    else:
        disapproved.append(nota)

total_approved = len(approved)
total_disapproved = len(disapproved)

total_average = sum(grades) / n if n > 0 else 0
average_approved = sum(approved) / total_approved if total_approved > 0 else 0
average_disapproved = sum(disapproved) / total_disapproved if total_disapproved > 0 else 0

print("Notas aprobadas:", total_approved)
print("Notas desaprobadas:", total_disapproved)
print("Promedio total:", total_average)
print("Promedio aprobadas:", average_approved)
print("Promedio desaprobadas:", average_disapproved)
