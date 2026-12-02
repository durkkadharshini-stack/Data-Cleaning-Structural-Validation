# Data Cleaning & Structural Validation

## Internship Task 1

### Objective
Transform raw, unstructured data into a reliable format for analysis by handling duplicate entries, missing values, inconsistent formats, and invalid values.

## Tools Used
- Python
- Pandas
- VS Code

## Project Files
- `raw_data.csv` – sample dataset containing duplicates, missing values, and inconsistent formats.
- `clean_data.py` – Python program that cleans and validates the dataset.
- `cleaned_data.csv` – generated cleaned dataset.
- `validation_report.txt` – generated summary of cleaning and validation checks.

## Steps to Run
1. Install Python.
2. Open this folder in VS Code.
3. Open the VS Code terminal.
4. Install Pandas:
   ```bash
   python -m pip install pandas
   ```
5. Run the program:
   ```bash
   python clean_data.py
   ```
6. Open `cleaned_data.csv` and `validation_report.txt` to see the results.

## Cleaning Operations
1. Removes rows without a Customer_ID.
2. Removes duplicate customers using Customer_ID (keeps the first occurrence).
3. Trims extra spaces and standardizes names and cities.
4. Converts emails to lowercase and fills missing text values.
5. Converts Age to numeric, treats values outside 0–100 as invalid, and fills missing/invalid ages with the median.
6. Converts dates to YYYY-MM-DD and marks unparseable dates as Unknown.
7. Removes non-digit characters from phone numbers and marks numbers that are not 10 digits as Not Provided.

## Structural Validation
The program checks that required columns are present, Customer_ID values are unique and non-missing, and all ages are within the allowed range.

## Note
This is a demonstration dataset created for the internship task. For a real company dataset, confirm business rules (such as valid age range, phone length, and duplicate key) before cleaning.
