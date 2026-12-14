import csv
import re
from datetime import datetime

# Read the original clinical dataset
with open("messy_samples.csv", newline = "", encoding="utf-8") as file:
    records = list(csv.DictReader(file))
print("Total records:", len(records))

# Standardize sample IDs
def clean_id(value):
    return re.sub(r"[-\s]", "", value).upper()

# Standardize sex coding
def clean_sex(value):
    value = value.strip().lower()

    if value in ("m", "male"):
        return "M"
    elif value in ("f", "female"):
        return "F" 
    elif value in ("u", "unknown"):
        return "U"
    elif value == "":
        return ""
    else:
        return "UNRECOGNIZED"

# Standardize enrollment sites
def clean_site(value):
    value = re.sub(r"[\s_-]+", "", value).lower()

    if value in ("sitea", "siteb", "sitec"):
        return "Site " + value[-1].upper()
    elif value == "":
        return ""
    else:
        return "UNRECOGNIZED"

# Standardize date of birth
def clean_dob(value):
    value = value.strip()

    if value =="":
        return""

    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            date = datetime.strptime(value, "%Y-%m-%d")

        elif re.fullmatch(r"\d{2}/\d{2}/\d{4}", value):
            date = datetime.strptime(value, "%m/%d/%Y")

        elif re.fullmatch(r"\d{2}-[A-Za-z]{3}-\d{4}", value):
            date = datetime.strptime(value, "%d-%b-%Y")

        elif re.fullmatch(r"\d{2}\.\d{2}\.\d{2}", value):
            month, day, year = map(int, value.split("."))
            year += 2000 if year <= 26 else 1900
            date = datetime(year, month, day)

        else:
            return "UNRECOGNIZED"

        return date.strftime("%Y-%m-%d")

    except ValueError:
        return "UNRECOGNIZED"


# Standardize glucose units
def clean_unit(value):
    value = value.strip().lower()

    if value == "mg/dl":
        return "mg/dL"
    elif value == "mmol/l":
        return "mmol/L"
    elif value == "":
        return ""
    else:
        return "UNRECOGNIZED"

# Clean glucose measurements
def clean_glucose(value):
    value = value.strip()

    if value in ("", "N/A"):
        return ""

    match = re.fullmatch(r"(\d+(\.\d+)?)\*?", value)

    if match:
        return float(match.group(1))
    else:
        return "UNRECOGNIZED"

# Convert glucose measurements to mg/dL
def convert_glucose(value, unit):
    value = clean_glucose(value)
    unit = clean_unit(unit)

    if isinstance(value, float) and unit == "mmol/L":
        return round(value * 180.156 / 10, 1), "mg/dL"

    return value, unit

# Standardize patient names
def clean_name(value):
    return value.strip().title()

# Apply cleaning functions to all records
cleaned_records = []

for row in records:
    cleaned = row.copy()

    cleaned["sample_id"] = clean_id(row["sample_id"])
    cleaned["patient_name"] = clean_name(row["patient_name"])
    cleaned["dob"] = clean_dob(row["dob"])
    cleaned["sex"] = clean_sex(row["sex"])
    cleaned["enrollment_site"] = clean_site(row["enrollment_site"])

    cleaned["glucose_value_raw"] = row["glucose_value"]
    cleaned["glucose_unit_raw"] = row["glucose_unit"]

    cleaned["glucose_value"], cleaned["glucose_unit"] = convert_glucose(
        row["glucose_value"], row["glucose_unit"]
    )

    cleaned_records.append(cleaned)

print("Total cleaned records:", len(cleaned_records))

# Export cleaned clinical data
with open ("samples_regex.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=cleaned_records[0].keys())
    writer.writeheader()
    writer.writerows(cleaned_records)

print("Cleaned data saved to samples_regex.csv")