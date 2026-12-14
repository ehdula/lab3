# AI Usage Documentation

## General AI Usage Statement

I used ChatGPT to assist me throughout Lab 3. ChatGPT helped me understand regular expressions, develop Python scripts, troubleshoot errors, understand terminal commands, interpret results, and organize my documentation. I worked through the Python scripts, executed commands in my own Conda environment, tested the scripts, and reviewed the resulting files. I also used Claude Opus to independently clean both datasets as required for the assignment.

## Example 1: Developing the Clinical Data Cleaning Script

### Prompt 

Can you help me develop a Python script using regular expressions to clean and standardize the clinical dataset? Please explain the code and how each function works.

### ChatGPT Response

ChatGPT helped me break the cleaning process into individual functions for standardizing sample IDs, patient names, dates of birth, sex, enrollment sites, glucose values, and measurement units. It explained how regular expressions could identify inconsistent formatting and how Python's CSV module could be used to read and write the data.

### How I Used the Response

I used this guidance while developing clean_samples.py. I worked through each function, tested the code, and reviewed the cleaned output to make sure the formatting was consistent.

## Example 2: Interpreting Questionable Glucose Measurements

### Prompt

Why are some of the glucose measurements unusually high after converting them from mmol/L to mg/dL, and how should I address this issue?

### ChatGPT Response

ChatGPT explained that the conversion followed the units recorded in the original dataset, but the unusually high results suggested that some measurements might have been labeled incorrectly. It recommended preserving the original glucose values and units rather than assuming what the correct measurements should have been.

### How I Used the Response

I retained the original glucose values and units in my cleaned dataset and discussed the questionable measurements in my comparison and failure mode analysis. This helped me understand the difference between correctly applying a cleaning rule and determining whether the original data is accurate.

## Independent AI Data Cleaning Using Claude

I used Claude Opus in two separate conversations to independently clean the clinical and FASTA datasets. Only the original datasets were provided to Claude, allowing its results to be compared with the regex-based outputs.

### Clinical Dataset

Input: messy_samples.csv
Output: samples_ai.csv

#### Prompt

Please independently clean the attached synthetic clinical dataset. Standardize sample IDs, patient names, dates of birth, sex coding, enrollment sites, glucose values, and measurement units, with conversions where necessary. Return a CSV named samples_ai.csv. Preserve all records, notes, and original glucose values and units in two additional columns. Leave missing values blank and do not invent information. Briefly explain your cleaning decisions, assumptions, and any ambiguous or problematic records. Use only the attached dataset. 

#### Summary of Claude's Response

Claude cleaned and standardized all 60 clinical records. It identified 13 glucose measurements with questionable units and left the cleaned values and units blank rather than converting them. The original measurements and units were preserved. Claude also identified potential date ambiguities and explained its assumptions.

### FASTA Dataset

Input: messy_sequences.fasta
Output: sequences_ai.csv

#### Initial Prompt

Please independently clean the attached synthetic FASTA dataset. Extract and standardize sample IDs, organism names, gene symbols, reported sequence lengths, and notes into separate columns. Return a CSV named sequences_ai.csv. Preserve all eight records, leave missing header information blank, and do not invent information. Briefly explain your cleaning decisions, assumptions, and any problematic records. Use only the attached dataset. 

#### Summary of Claude's Response

Claude extracted and standardized information from all eight FASTA records. It also identified discrepancies between the reported sequence lengths and the actual number of bases. However, the initial output contained additional columns and DNA sequences that were not needed for the comparison.

#### Follow-Up Prompt

Please revise sequences_ai.csv to include only the following five columns in this order: sample_id, organism, gene, reported_length, notes. Preserve all eight records and the existing cleaned values. Do not include additional columns or DNA sequences. Keep missing reported lengths blank and return the revised CSV.

#### Summary of Claude's Revised Response

Claude returned a revised CSV containing all eight records and the five requested columns. Missing reported sequence lengths were left blank.

## Verification and Review

I compared the AI-generated outputs with the regex-generated outputs using the diff command. The final FASTA outputs were identical, while the main difference between the clinical outputs involved the handling of 13 questionable glucose measurements. I examined specific examples of these differences and discussed them in COMPARISON.md, along with the strengths and limitations of both cleaning methods.




