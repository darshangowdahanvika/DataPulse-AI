
from db_config import connect_database

print("DATAPULSE CUSTOMER ANALYTICS")
print("--------------------------------")

# DATABASE CONNECTION
connection = connect_database()

print("Database connected successfully!")

cursor = connection.cursor()

# TOTAL REVENUE
cursor.execute("""
    SELECT SUM(price * quantity)
    FROM sales
""")

total_revenue = cursor.fetchone()[0]
print("Total Revenue:", total_revenue)

# TOTAL PROFIT
cursor.execute("""
    SELECT SUM((price - cost) * quantity)
    FROM sales
""")

total_profit = cursor.fetchone()[0]
print("Total Profit:", total_profit)

# TOTAL QUANTITY SOLD
cursor.execute("""
    SELECT SUM(quantity)
    FROM sales
""")

total_quantity = cursor.fetchone()[0]
print("Total Quantity Sold:", total_quantity)

# AVERAGE PRODUCT PRICE
cursor.execute("""
    SELECT AVG(price)
    FROM sales
""")

average_price = cursor.fetchone()[0]
print("Average Product Price:", average_price)

# MOST PROFITABLE CUSTOMER
cursor.execute("""
    SELECT
        customers.customer_name,
        SUM((sales.price - sales.cost) * sales.quantity) AS total_profit
    FROM sales
    INNER JOIN customers
    ON sales.customer_id = customers.customer_id
    GROUP BY customers.customer_name
    ORDER BY total_profit DESC
    LIMIT 1
""")

best_customer = cursor.fetchone()

print("Most Profitable Customer:", best_customer[0])
print("Customer Profit:", best_customer[1])

# CLOSE DATABASE CONNECTION
cursor.close()
connection.close()

print("--------------------------------")
print("Database connection closed.")
