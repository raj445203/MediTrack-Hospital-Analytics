
import pandas as pd
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "data" / "raw" / "hospital_er.csv"
output_path = BASE_DIR / "data" / "processed" / "hospital_er_clean.csv"


# 2. Load data
df = pd.read_csv(input_path)
print("Original shape:", df.shape)

# 3. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

print("\nColumn names:")
print(df.columns.tolist())


# 4. Remove exact duplicate rows
print("\nExact duplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# 5. Remove personally identifying columns
private_columns = [
    "patient_id",
    "patient_first_initial",
    "patient_last_name"
]

df = df.drop(
    columns=private_columns,
    errors="ignore"
)

# 6. Convert admission date
df["patient_admission_date"] = pd.to_datetime(
    df["patient_admission_date"],
    errors="coerce",
    dayfirst=True
)

# 7. Convert numeric columns
numeric_columns = [
    "patient_age",
    "patient_waittime",
    "patient_satisfaction_score"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

# 8. Standardize admission status
def clean_admission_status(value):
    value = str(value).strip().lower()

    if value in ["true", "yes", "1"]:
        return "Admitted"

    if value in ["false", "no", "0"]:
        return "Not Admitted"

    return "Unknown"

df["patient_admission_flag"] = (
    df["patient_admission_flag"]
    .apply(clean_admission_status)
)

# 9. Handle missing department referrals
df["department_referral"] = (
    df["department_referral"]
    .fillna("Not recorded")
)

# 10. Create date features
df["visit_year"] = (
    df["patient_admission_date"].dt.year
)

df["visit_month"] = (
    df["patient_admission_date"].dt.month
)

df["visit_month_name"] = (
    df["patient_admission_date"].dt.month_name()
)

df["visit_day"] = (
    df["patient_admission_date"].dt.day_name()
)

df["visit_hour"] = (
    df["patient_admission_date"].dt.hour
)

# 11. Create age groups
df["age_group"] = pd.cut(
    df["patient_age"],
    bins=[-1, 17, 34, 49, 64, 120],
    labels=[
        "0-17",
        "18-34",
        "35-49",
        "50-64",
        "65+"
    ]
)

# 12. Save cleaned data
output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(output_path, index=False)

# 13. Final report
print("\nCleaning completed!")
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nCleaned data preview:")
print(df.head())

print("\nSaved to:", output_path)
