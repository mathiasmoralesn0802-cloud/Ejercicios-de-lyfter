
sales = [
	{
		'date': '27/02/23',
		'customer_email': 'mathias@gmail.com',
		'items': [
			{
				'name': 'Lava Lamp',
				'upc': 'ITEM-453',
				'unit_price': 65.76,
			},
			{
				'name': 'Iron',
				'upc': 'ITEM-324',
				'unit_price': 32.45,
			},
			{
				'name': 'Basketball',
				'upc': 'ITEM-432',
				'unit_price': 12.54,
			},
		],
	},
	{
		'date': '27/02/23',
		'customer_email': 'mary@gmail.com',
		'items': [
			{
				'name': 'Lava Lamp',
				'upc': 'ITEM-453',
				'unit_price': 65.76,
			},
			{
				'name': 'Key Holder',
				'upc': 'ITEM-23',
				'unit_price': 5.42,
			},
		],
	},
	{
		'date': '26/02/23',
		'customer_email': 'amanda@gmail.com',
		'items': [
			{
				'name': 'Key Holder',
				'upc': 'ITEM-23',
				'unit_price': 3.42,
			},
			{
				'name': 'Basketball',
				'upc': 'ITEM-432',
				'unit_price': 17.54,
			},
		],
	},
]
result = {}
for sale in sales: 
    for item in sale['items']:
        upc = item["upc"]
        price = item["unit_price"]
        if upc in result: 
            result[upc] += price 
        else: 
            result[upc] = price 
print(result)

#Ejercicio2
employees = [
    {"name": "Mathias", "email": "mathias@empresa.com", "department": "tecnologia"},
    {"name": "Carlos", "email": "carlos@empresa.com", "department": "ventas"},
    {"name": "Daniel", "email": "daniel@empresa.com", "department": "tecnologia"},
    {"name": "Valeria", "email": "valeria@empresa.com", "department": "Recursos Humanos"},
]
result = {}
for employee in employees:
    department = employee["department"]
    if department not in result:
        result[department] = []

    result[department].append(employee)
print(result)

#Ejercicio3
products = [
    {"name": "Monitor", "category": "Electrónica", "price": 500},
    {"name": "Teclado", "category": "Electrónica", "price": 70},
    {"name": "Silla", "category": "Muebles", "price": 160},
    {"name": "Mesa", "category": "Muebles", "price": 180},
    {"name": "Mouse", "category": "Electrónica", "price": 25},
]
totals = {}
for product in products:
    category = product["category"]
    price = product["price"]
    if category in totals:
        totals[category] += price 
    else:
        totals[category] = price
print("Total de ventas por categoria:")
for category, total in totals.items():
    print(category, ":", totals[category])