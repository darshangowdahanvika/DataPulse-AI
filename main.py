products = ["Laptop", "Mobile", "Tablet", "Headphones"]

prices = [50000, 20000, 15000, 2000]

costs = [40000, 16000, 12000, 1500]

quantities = [1, 2, 2, 3]

total_revenue = 0
total_cost = 0
total_profit = 0

for i in range(len(products)):

    revenue = prices[i] * quantities[i]
    cost = costs[i] * quantities[i]
    profit = revenue - cost

    total_revenue += revenue
    total_cost += cost
    total_profit += profit

    print("\nProduct:", products[i])
    print("Revenue:", revenue)
    print("Cost:", cost)
    print("Profit:", profit)

print("\n======================")
print("BUSINESS SUMMARY")
print("======================")
print("Total Revenue:", total_revenue)
print("Total Cost:", total_cost)
print("Total Profit:", total_profit)
