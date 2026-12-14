# Lab 3: Parsing Messy Health or Genomic Data

## Project Overview

This lab compares regex-based and AI-assisted data cleaning using a synthetic clinical dataset containing 60 samples and a FASTA dataset containing eight sequences. Python was used for regex-based cleaning, and Claude was used to independently clean both datasets.

## Project Files

| File | Description |
|---|---|
| `messy_samples.csv` | Original clinical dataset |
| `messy_sequences.fasta` | Original FASTA dataset |
| `clean_samples.py` | Python script for clinical data cleaning |
| `clean_sequences.py` | Python script for FASTA header extraction |
| `samples_regex.csv` | Regex-cleaned clinical data |
| `sequences_regex.csv` | Regex-cleaned FASTA data |
| `samples_ai.csv` | AI-cleaned clinical data |
| `sequences_ai.csv` | AI-cleaned FASTA data |
| `make_analytic_table.py` | Generates the graduate analytic table |
| `environment.yml` | Conda environment configuration |
| `COMPARISON.md` | Comparison, failure mode analysis, and graduate addendum |
| `AI_USAGE.md` | Documentation of AI use and prompts |
| `.gitignore` | Excludes unnecessary files from the repository |

## Environment Setup

This lab was completed using Python 3.14 in a Conda environment through Ubuntu WSL and VS Code. No additional Python packages are required.

To recreate the environment:

```bash
conda env create -f environment.yml
conda activate lab3
```

## Running the Scripts

Run the following commands from the lab3 directory:

```bash
python clean_samples.py
python clean_sequences.py
python make_analytic_table.py
```

- `clean_samples.py` reads `messy_samples.csv` and produces `samples_regex.csv`.
- `clean_sequences.py` reads `messy_sequences.fasta` and produces `sequences_regex.csv`.
- `make_analytic_table.py` reads `samples_regex.csv` and produces `analytic_table.md`.

The first two scripts generate the regex-cleaned CSV files. The third script generates the table included in the graduate addendum in `COMPARISON.md`.

The AI-cleaned CSV files were generated separately using Claude. The prompts are documented in `AI_USAGE.md`.

## Data Source

Both original datasets were provided by the instructor and contain synthetic data rather than real patient information.

## Limitations

Some glucose measurements have questionable original units, and some FASTA headers contain reported lengths that do not match the actual sequence lengths. These issues are discussed in `COMPARISON.md`.