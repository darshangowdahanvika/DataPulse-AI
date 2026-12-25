
import csv
from db_config import connect_database

print("DATAPULSE CSV TO POSTGRESQL LOADER")
print("--------------------------------")

# DATABASE CONNECTION
connection = connect_database()

print("PostgreSQL connected successfully!")

cursor = connection.cursor()

# READ CLEANED CSV FILE
with open("etl_cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

print("CSV file loaded successfully!")
print("Total records:", len(records))

# INSERT DATA INTO POSTGRESQL
for row in records:
    cursor.execute(
        """
        INSERT INTO sales (product, price, cost, quantity)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (product) DO NOTHING
        """,
        (
            row["Product"],
            row["Price"],
            row["Cost"],
            row["Quantity"]
        )
    )

connection.commit()

print("Records processed successfully!")

# CLOSE DATABASE CONNECTION
cursor.close()
connection.close()

print("Database connection closed.")
