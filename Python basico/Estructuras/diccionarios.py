sales = [
    {
        'date': '27/02/23',
        'customer_email': 'joe@gmail.com',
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
        'customer_email': 'david@gmail.com',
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

total_sales_by_upc = {}

for sale in sales:
    for item in sale.get('items', []):
        upc = item.get('upc')
        unit_price = item.get('unit_price', 0)

        if upc in total_sales_by_upc:
            total_sales_by_upc[upc] += unit_price
        else:
            total_sales_by_upc[upc] = unit_price

print("1. Total sales by UPC:")
for upc, total_sales in total_sales_by_upc.items():
    print(f"UPC: {upc}, Total Sales: ${total_sales}")


print("\n2. Employees by department\n")

employees = [
    {"name": "Carlos", "email": "carlos@empresa.com", "department": "Ventas"},
    {"name": "Ana", "email": "ana@empresa.com", "department": "TI"},
    {"name": "Luis", "email": "luis@empresa.com", "department": "Ventas"},
    {"name": "Sofía", "email": "sofia@empresa.com", "department": "RRHH"},
]

grouped_employees = {}

for employee in employees:
    department = employee.get("department")
    if department not in grouped_employees:
        grouped_employees[department] = []

    grouped_employees[department].append(employee)

print("Empleados agrupados por departamento:")
for department, employees in grouped_employees.items():
    print(f"\nDepartamento: {department}")
    for employee in employees:
        print(
            f"Nombre: {employee.get('name')}, Email: {employee.get('email')}")


products = [
    {"name": "Monitor", "category": "Electrónica", "price": 200},
    {"name": "Teclado", "category": "Electrónica", "price": 50},
    {"name": "Silla", "category": "Muebles", "price": 120},
    {"name": "Mesa", "category": "Muebles", "price": 180},
    {"name": "Mouse", "category": "Electrónica", "price": 25},
]

# Acumulate by category
total_sales_by_category = {}
for product in products:
    category = product.get("category")
    price = product.get("price", 0)

    if category in total_sales_by_category:
        total_sales_by_category[category] += price
    else:
        total_sales_by_category[category] = price

print("\n3. Total de ventas por categoría:")
for category, total_sales in total_sales_by_category.items():
    print(f"Categoría: {category}, Total de ventas: ${total_sales}")
