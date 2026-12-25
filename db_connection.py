
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

print("DATAPULSE DATABASE READER")
print("--------------------------------")

# CONNECT TO DATABASE
connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

print("Database connected!")

# CREATE CURSOR
cursor = connection.cursor()

# READ DATA
cursor.execute("SELECT * FROM sales")

# FETCH ALL RECORDS
records = cursor.fetchall()

# DISPLAY RECORDS
for row in records:
    print(row)

# CLOSE CONNECTION
cursor.close()
connection.close()

print("--------------------------------")
print("Database connection closed.")
