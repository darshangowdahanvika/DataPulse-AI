
import csv

print("DATAPULSE ETL PIPELINE")
print("--------------------------------")

# EXTRACT
with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

print("Data extraction completed!")
print("Total records extracted:", len(data))

# CALCULATE AVERAGE PRICE

prices = []

for row in data:
    try:
        price = float(row["Price"])
        if price > 0:
            prices.append(price)
    except ValueError :
        print("Invalid price  detected:", row["Product"])

average_price = sum(prices) / len(prices)

print("--------------------------------")
print("Average product price:", average_price)


# CHECK: Detect missing values

missing_count = 0

for row in data:
    for column in row:
        if row[column] == "":
            missing_count += 1
            print("Missing value found:", column)

print("--------------------------------")
print("Total missing values:", missing_count)
# FILTER INVALID RECORDS

valid_data = []

for row in data:
    raw_price = row["Price"].strip()

    # Keep blank prices for missing-value replacement
    if raw_price == "":
        valid_data.append(row)
        continue

    try:
        price = float(raw_price)

        if price > 0:
            valid_data.append(row)
        else:
            print("Rejected invalid record:", row["Product"])

    except ValueError:
        print("Rejected non-numeric record:", row["Product"])

print("Valid records:", len(valid_data))
# TRANSFORM: Remove duplicates first

cleaned_data = []
seen_records = []

for row in valid_data:
    record = tuple(row.values())

    if record not in seen_records:
        seen_records.append(record)
        cleaned_data.append(row)

print("--------------------------------")
print("Duplicates removed:", len(valid_data) - len(cleaned_data))

# Calculate average using unique records

prices = []

for row in cleaned_data:
    try:
        price = float(row["Price"])

        if price > 0:
            prices.append(price)

    except ValueError:
        print("Skipping invalid price:", row["Product"])

if len(prices) > 0:
    average_price = sum(prices) / len(prices)
else:
    average_price = 0

# Replace missing prices

for row in cleaned_data:
    if row["Price"] == "":
        row["Price"] = str(average_price)
        print("Missing price replaced:", row["Product"])

print("Average unique product price:", average_price)
print("Cleaned records:", len(cleaned_data))


# LOAD: Save cleaned data

with open("etl_cleaned_data.csv", "w", newline="") as file:
    fieldnames = ["Product", "Price", "Cost", "Quantity"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(cleaned_data)

print("--------------------------------")
print("Data loading completed!")
print("Cleaned dataset saved successfully!")
 

# DATA QUALITY VALIDATION

print("--------------------------------")
print("DATAPULSE DATA QUALITY VALIDATION")

validation_missing = 0

with open("etl_cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        for column in row:
            if row[column] == "":
                validation_missing += 1

print("Missing values in cleaned data:", validation_missing)

# CHECK DUPLICATE RECORDS

validation_seen = []
validation_duplicates = 0

with open("etl_cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        record = tuple(row.values())

        if record in validation_seen:
            validation_duplicates += 1
        else:
            validation_seen.append(record)

print("Duplicate records in cleaned data:", validation_duplicates)

# CHECK INVALID PRICES

# CHECK INVALID PRICES

invalid_prices = 0

with open("etl_cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            price = float(row["Price"])

            if price <= 0:
                invalid_prices += 1
                print("Invalid price found:", row["Product"])

        except ValueError:
            print("Skipping non-numeric price:", row["Product"])

print("Invalid prices:", invalid_prices)

# CHECK NON-NUMERIC PRICES

non_numeric_prices = 0

with open("etl_cleaned_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            float(row["Price"])

        except ValueError:
            non_numeric_prices += 1
            print("Non-numeric price found:", row["Product"])

print("Non-numeric prices:", non_numeric_prices)