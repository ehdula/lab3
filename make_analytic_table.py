import csv

# Read the cleaned clinical dataset
with open("samples_regex.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Select the columns needed for the analytic table
columns = [
    ("Sample ID", "sample_id"),
    ("Glucose value", "glucose_value"),
    ("Glucose unit", "glucose_unit"),
    ("Patient name", "patient_name"),
    ("Date of birth", "dob"),
    ("Sex", "sex"),
    ("Enrollment site", "enrollment_site"),
    ("Notes", "notes")
]

# Build the Markdown table
lines = [
    "| " + " | ".join(label for label, key in columns) + " |",
    "| " + " | ".join("---" for label, key in columns) + " |"
]

for record in records:
    values = []
    for label, key in columns:
        value = record.get(key, "").strip()
        values.append(value.replace("|", "\\|") if value else "—")

    lines.append("| " + " | ".join(values) + " |")

# Save the table
with open("analytic_table.md", "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

print("Samples included:", len(records))
print("Analytic table saved to analytic_table.md")
