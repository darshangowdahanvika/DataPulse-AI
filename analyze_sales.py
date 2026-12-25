import csv

total_revenue = 0
total_cost = 0
total_profit = 0

with open("sales_data.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        product = row["Product"]
        price = int(row["Price"])
        cost = int(row["Cost"])
        quantity = int(row["Quantity"])

        revenue = price * quantity
        product_cost = cost * quantity
        profit = revenue - product_cost

        total_revenue += revenue
        total_cost += product_cost
        total_profit += profit

        print("\nProduct:", product)
        print("Revenue:", revenue)
        print("Cost:", product_cost)
        print("Profit:", profit)

print("\n==========================")
print("DATAPULSE BUSINESS SUMMARY")
print("==========================")

print("Total Revenue:", total_revenue)
print("Total Cost:", total_cost)
print("Total Profit:", total_profit)