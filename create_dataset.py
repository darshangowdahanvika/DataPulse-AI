import csv

products = [
    ["Product", "Price", "Cost", "Quantity"],
    ["Laptop", 50000, 40000, 1],
    ["Mobile", 20000, 16000, 2],
    ["Tablet", 15000, 12000, 2],
    ["Headphones", 2000, 1500, 3]
]

with open("sales_data.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerows(products)

print("Sales dataset created successfully!")