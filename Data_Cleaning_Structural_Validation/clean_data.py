import pandas as pd
from pathlib import Path

# This script cleans raw_data.csv and creates cleaned_data.csv + validation_report.txt.

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "raw_data.csv"
OUTPUT_FILE = BASE_DIR / "cleaned_data.csv"
REPORT_FILE = BASE_DIR / "validation_report.txt"


def clean_dataset(data):
    original_rows = len(data)
    report = []

    # 1. Remove rows that do not have a Customer_ID.
    missing_id_rows = int(data["Customer_ID"].isna().sum())
    data = data.dropna(subset=["Customer_ID"]).copy()
    data["Customer_ID"] = data["Customer_ID"].astype(str).str.strip()

    # 2. Remove duplicate customers using Customer_ID.
    before_dedup = len(data)
    data = data.drop_duplicates(subset=["Customer_ID"], keep="first").copy()
    duplicates_removed = before_dedup - len(data)

    # 3. Clean text fields.
    for column in ["Name", "Email", "City"]:
        data[column] = data[column].fillna("").astype(str).str.strip()

    data["Name"] = data["Name"].replace("", "Unknown").str.title()
    data["Email"] = data["Email"].str.lower().replace("", "Not Provided")
    data["City"] = data["City"].replace("", "Unknown").str.title()

    # 4. Validate Age. Values outside 0-100 are treated as missing.
    data["Age"] = pd.to_numeric(data["Age"], errors="coerce")
    invalid_age_count = int((data["Age"].notna() & ~data["Age"].between(0, 100)).sum())
    data.loc[~data["Age"].between(0, 100), "Age"] = pd.NA
    age_missing_before_fill = int(data["Age"].isna().sum())
    median_age = data["Age"].median()
    if pd.isna(median_age):
        median_age = 0
    data["Age"] = data["Age"].fillna(median_age).round().astype(int)

    # 5. Convert different date formats into YYYY-MM-DD.
    parsed_dates = pd.to_datetime(data["Join_Date"], format="mixed", dayfirst=True, errors="coerce")
    invalid_date_count = int(parsed_dates.isna().sum())
    data["Join_Date"] = parsed_dates.dt.strftime("%Y-%m-%d").fillna("Unknown")

    # 6. Keep only digits in phone numbers; mark missing/invalid values.
    data["Phone"] = data["Phone"].fillna("").astype(str).str.replace(r"\D", "", regex=True)
    invalid_phone_count = int((data["Phone"].ne("") & data["Phone"].str.len().ne(10)).sum())
    data.loc[data["Phone"].str.len().ne(10), "Phone"] = "Not Provided"

    report.append(f"Original rows: {original_rows}")
    report.append(f"Rows removed because Customer_ID was missing: {missing_id_rows}")
    report.append(f"Duplicate customer rows removed: {duplicates_removed}")
    report.append(f"Invalid ages changed to missing before filling: {invalid_age_count}")
    report.append(f"Missing/invalid ages filled using median: {age_missing_before_fill}")
    report.append(f"Invalid dates marked as Unknown: {invalid_date_count}")
    report.append(f"Invalid phone numbers marked as Not Provided: {invalid_phone_count}")
    report.append(f"Final rows: {len(data)}")

    # 7. Structural validation checks.
    required_columns = ["Customer_ID", "Name", "Email", "Age", "Join_Date", "City", "Phone"]
    missing_columns = [col for col in required_columns if col not in data.columns]
    duplicate_ids_remaining = int(data["Customer_ID"].duplicated().sum())
    missing_customer_ids_remaining = int(data["Customer_ID"].isna().sum())
    age_values_valid = bool(data["Age"].between(0, 100).all())

    report.append("")
    report.append("STRUCTURAL VALIDATION")
    report.append(f"Required columns present: {len(missing_columns) == 0}")
    report.append(f"Duplicate Customer_ID values remaining: {duplicate_ids_remaining}")
    report.append(f"Missing Customer_ID values remaining: {missing_customer_ids_remaining}")
    report.append(f"All ages between 0 and 100: {age_values_valid}")

    return data, report


def main():
    if not INPUT_FILE.exists():
        print("Error: raw_data.csv was not found in this folder.")
        return

    raw_data = pd.read_csv(INPUT_FILE)
    cleaned_data, report = clean_dataset(raw_data)

    cleaned_data.to_csv(OUTPUT_FILE, index=False)
    REPORT_FILE.write_text("\n".join(report), encoding="utf-8")

    print("DATA CLEANING COMPLETED SUCCESSFULLY")
    print(f"Cleaned dataset saved to: {OUTPUT_FILE.name}")
    print(f"Validation report saved to: {REPORT_FILE.name}")
    print("\n".join(report))


if __name__ == "__main__":
    main()
