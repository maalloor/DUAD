# EJERCICIO 1
hotel = {
  "nombre": "Wilderness Resort",
  "numero_de_estrellas": 5,
  "habitaciones": [
    {
      "numero": 100,
      "piso": 1,
      "precio_por_noche": 180.00
    },
    {
      "numero": 202,
      "piso": 2,
      "precio_por_noche": 180.00
    },
    {
      "numero": 305,
      "piso": 3,
      "precio_por_noche": 200.00
    }
  ]
}
print(hotel)
# EJERCICIO 2
list_a = ["first_name", "last_name" , "age"]
list_b = ["Manuel", "Loor Macias", 25]
dictionary = {}

for i in range(len(list_a)):
  dictionary[list_a[i]] = list_b[i]

print(dictionary)

# EJERCICIO 3
list_of_keys = ['access_level', 'age']
employee = {
  'name': 'Manuel',
  'email': 'alejandro.loor7@gmail.com',
  'access_level': 5,
  'age': 25
}

for key in list_of_keys:
  if key in employee:
    employee.pop(key)
print(employee)