
import os
import csv
import psycopg2
from dotenv import load_dotenv

load_dotenv()

print("DATAPULSE CSV TO POSTGRESQL LOADER")
print("--------------------------------")

# DATABASE CONNECTION
connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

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
