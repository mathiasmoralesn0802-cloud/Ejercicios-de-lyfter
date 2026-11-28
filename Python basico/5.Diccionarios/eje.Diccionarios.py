#Ejercicio 1
hotel = {
    "nombre" : "Hotel Costa Rica",
    "numero_de_estrellas" : 5,
    "habitaciones" : [

        {
            "numero" : 101,
            "piso" : 1,
            "precio_por_noche" : 50000
        },
        {
            "numero" : 202,
            "piso" : 2,
            "precio_por_noche" : 60000
        },
        { 
                "numero" : 303,
                "piso" : 3, 
                "precio_por_noche" : 80000
        }
    ]
}
print(hotel)

#Ejercicio 2 
list_a = ['first_name', 'last_name', 'role']
list_b = ['Mathias', 'Morales', 'Software Engineer']
my_dictionary = {}
for i in range(len(list_a)):
    my_dictionary[list_a[i]] = list_b[i]

print(my_dictionary)
#Ejercicio 3 
list_of_keys = ['access_level', 'age']
employee = {
    'name': 'Mathias',
    'email': 'mathias.@corp.com',
    'access_level': 5,
    'age' : 20
}
for key in list_of_keys:
    employee.pop(key)
print(employee)