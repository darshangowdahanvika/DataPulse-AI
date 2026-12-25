
import csv

print("DATAPULSE DATA QUALITY ENGINE")
print("--------------------------------")

seen_records = []
duplicate_count = 0
missing_count = 0

with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        # Check missing values
        for column in row:
            if row[column] == "":
                missing_count += 1
                print("Missing value found:", column)

        # Check duplicate records
        record = tuple(row.values())

        if record in seen_records:
            duplicate_count += 1
            print("Duplicate record found:", row)
        else:
            seen_records.append(record)

print("--------------------------------")
print("Total missing values:", missing_count)
print("Total duplicate records:", duplicate_count)
print("Data quality check completed!")
