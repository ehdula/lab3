import csv
import re

# Read FASTA headers
with open ("messy_sequences.fasta", encoding="utf-8") as file:
    headers = [line.strip() for line in file if line.startswith(">")]

print("Total headers:", len(headers))

# Extract and standardize sample IDs
def clean_id(header):
    match = re.search(r"^>(?:sample|seq)[_-]?(\d+)", header, re.I)

    if match:
        return "sample_" + match.group(1).zfill(3)
    else:
        return "UNRECOGNIZED"

# Extract and standardize organism names
def clean_organism(header):
    match = re.search(r"\b(?:Homo[\s_]+|H\.?)sapiens\b", header, re.I)

    if match:
        return "Homo sapiens"
    else:
        return "UNRECOGNIZED"

# Extract gene symbols
def clean_gene(header):
    match = re.search(r"\b(?:gene|target)\s*[:=]\s*([\w-]+)", header, re.I)

    if not match:
        match = re.search(r"[|;]\s*([A-Z][A-Z0-9-]*)\s*(?=[|;]|$)", header)

    if match:
        return match.group(1).upper()
    else:
        return "UNRECOGNIZED"

# Extract reported sequence lengths
def clean_length(header):
    match = re.search(r"\b(?:len|length)\s*[:=]\s*(\d+)", header, re.I)

    if not match:
        match = re.search(r"\b(\d+)\s*bp\b", header, re.I)

    if match:
        return int(match.group(1))
    else:
        return ""

# Extract notes from FASTA headers
def clean_notes(header):
    match = re.search(r"\bnote\s*[:=]\s*([^|;]+)", header, re.I)

    if match:
        return match.group(1).strip()
    else:
        return ""

# Combine extracted FASTA fields
cleaned_records = []

for header in headers:
    cleaned = {
        "sample_id": clean_id(header),
        "organism": clean_organism(header),
        "gene": clean_gene(header),
        "reported_length": clean_length(header),
        "notes": clean_notes(header)
    }

    cleaned_records.append(cleaned)

print("Total cleaned records:", len(cleaned_records))

# Export cleaned FASTA data
with open("sequences_regex.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=cleaned_records[0].keys())
    writer.writeheader()
    writer.writerows(cleaned_records)

print("Cleaned data saved to sequences_regex.csv")

