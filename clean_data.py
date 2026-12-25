
import csv

cleaned_records = []
seen_records = []
original_count = 0
duplicate_count = 0

with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        original_count += 1

        record = tuple(row.values())

        if record not in seen_records:
            seen_records.append(record)
            cleaned_records.append(row)
        else:
            duplicate_count += 1

print("DATAPULSE AUTOMATIC DATA CLEANER")
print("--------------------------------")
print("Original records:", original_count)
print("Cleaned records:", len(cleaned_records))
print("Duplicates removed:", duplicate_count)

with open("cleaned_sales_data.csv", "w", newline="") as file:
    fieldnames = ["Product", "Price", "Cost", "Quantity"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(cleaned_records)

print("Cleaned dataset saved successfully!")

print("--------------------------------")
print("VERIFYING CLEANED DATA")

verified_records = []
verified_duplicates = 0

with open("cleaned_sales_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        record = tuple(row.values())

        if record in verified_records:
            verified_duplicates += 1
        else:
            verified_records.append(record)

print("Verified records:", len(verified_records))
print("Remaining duplicates:", verified_duplicates)
print("Verification completed!")