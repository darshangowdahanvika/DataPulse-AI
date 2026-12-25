
from db_config import connect_database

print("DATAPULSE DATABASE READER")
print("--------------------------------")

# CONNECT TO DATABASE
connection = connect_database()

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
