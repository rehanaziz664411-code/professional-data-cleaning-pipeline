# =========================
# STEP 1: IMPORT LIBRARIES
# =========================
import pandas as pd
import numpy as np

print("[Step 1] Libraries imported")


# =========================
# STEP 2: LOAD DATASET
# =========================
df = pd.read_csv("dataset.csv")
print("[Step 2] Dataset Loaded:", df.shape)
print(df)

# =========================
# STEP 3: BASIC EXPLORATION (PRO LEVEL)
# =========================
print("\n================ BASIC EXPLORATION ================\n")

# Preview
print("\n--- FIRST 10 ROWS ---")
print(df.head(10))

print("\n--- LAST 10 ROWS ---")
print(df.tail(10))

# Shape
print("\n--- DATASET SHAPE ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# Info
print("\n--- DATA INFO ---")
df.info()

# Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))
 
# Missing values (count + %)
print("\n--- MISSING VALUES REPORT ---")

missing_count = df.isnull().sum()
missing_percent = (missing_count / len(df)) * 100

missing_report = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing %": missing_percent.round(2)
})

print(missing_report)

# Duplicates
print("\n--- DUPLICATES ---")
print("Total duplicate rows:", df.duplicated().sum())

# Unique values
print("\n--- UNIQUE VALUES ---")
print(df.nunique())

# Memory usage
print("\n--- MEMORY USAGE ---")
print(df.memory_usage(deep=True))

# Random sample
print("\n--- RANDOM SAMPLE ---")
print(df.sample(5))


print("\n================ END BASIC EXPLORATION ================\n")


# =========================
# STEP 4: CLEAN COLUMN NAMES
# =========================
df.columns = df.columns.str.strip()


# =========================
# STEP 5: NUMERIC HANDLING
# =========================
numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

print("\n[STEP 5] Numeric cleaned:", list(numeric_cols))


# =========================
# STEP 6: CATEGORICAL HANDLING
# =========================
cat_cols = df.select_dtypes(include=["object"]).columns

for col in cat_cols:
    df[col] = df[col].astype(str).str.strip()
    df[col] = df[col].replace("nan", np.nan)

    if df[col].mode().empty:
        df[col] = df[col].fillna("Unknown")
    else:
        df[col] = df[col].fillna(df[col].mode()[0])

print("\n[STEP 6] Categorical cleaned:", list(cat_cols))


# =========================
# STEP 7: BOOLEAN HANDLING
# =========================
bool_cols = []

for col in df.columns:
    values = df[col].dropna().astype(str).str.lower()

    if values.isin(["true", "false", "yes", "no", "0", "1"]).mean() > 0.8:
        bool_cols.append(col)

for col in bool_cols:
    df[col] = df[col].astype(str).str.lower().map({
        "true": True,
        "false": False,
        "yes": True,
        "no": False,
        "1": True,
        "0": False
    })

print("\n[STEP 7] Boolean cleaned:", bool_cols)


# =========================
# STEP 8: DATETIME HANDLING
# =========================
date_cols = [col for col in df.columns if "date" in col.lower()]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce", dayfirst=True)

    # forward fill missing dates
    df[col] = df[col].ffill()

print("\n[STEP 8] Date columns cleaned:", date_cols)


# =========================
# STEP 9: FINAL CLEAN CHECK
# =========================
print("\n--- FINAL MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- FINAL DATA TYPES ---")
print(df.dtypes)


# =========================
# STEP 10: SAVE CLEAN DATASET
# =========================
df.to_csv("cleaned_dataset.csv", index=False)

print("\n[DONE] Professional clean dataset saved successfully!")