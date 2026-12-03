"""Data cleaning pipeline: raw_data.csv -> cleaned_data.csv"""
import numpy as np
import pandas as pd

def load(path="data/raw_data.csv"):
    return pd.read_csv(path)

def quality_report(df, title="DATA QUALITY REPORT"):
    print(f"\n{'=' * 55}\n{title}\n{'=' * 55}")
    print(f"Rows: {df.shape[0]}  Columns: {df.shape[1]}")
    print(f"Duplicate rows : {df.duplicated().sum()}")
    print("Missing values per column:")
    missing = df.isna().sum()
    missing = missing[missing > 0]
    print(missing.to_string() if len(missing) else "  none")

def clean(df):
    df = df.copy()
    log = {"rows_before": len(df)}

    # 1. Remove duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    log["duplicates_removed"] = log["rows_before"] - len(df)

    # 2. Standardise text columns
    df["department"] = (df["department"].str.strip().str.title()
                        .replace({"Hr": "HR", "It": "IT"}))
    df["city"] = df["city"].str.strip().str.title()
    df["gender"] = (df["gender"].str.strip().str.lower()
                    .map({"male": "Male", "m": "Male", "female": "Female", "f": "Female"}))

    # 3. Fix salary stored as text ("Rs. 45,000")
    df["salary"] = pd.to_numeric(
        df["salary"].astype(str).str.replace(r"[^\d.]", "", regex=True), errors="coerce")

    # 4. Parse mixed date formats
    formats = ["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"]
    parsed = pd.Series(pd.NaT, index=df.index)
    for fmt in formats:
        parsed = parsed.fillna(pd.to_datetime(df["join_date"], format=fmt, errors="coerce"))
    df["join_date"] = parsed

    # 5. Invalid values -> NaN (then imputed)
    invalid_age = ~df["age"].between(18, 65)
    invalid_exp = ~df["experience_years"].between(0, 45)
    log["invalid_age"] = int(invalid_age.sum() - df["age"].isna().sum())
    df.loc[invalid_age, "age"] = np.nan
    df.loc[invalid_exp, "experience_years"] = np.nan

    # 6. Cap salary outliers with the IQR rule
    q1, q3 = df["salary"].quantile([.25, .75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    log["salary_outliers_capped"] = int(((df["salary"] < lo) | (df["salary"] > hi)).sum())
    df["salary"] = df["salary"].clip(lo, hi)

    # 7. Impute missing values
    for col in ["age", "salary", "performance_score", "experience_years"]:
        df[col] = df[col].fillna(df[col].median())
    df["city"] = df["city"].fillna(df["city"].mode()[0])
    df["gender"] = df["gender"].fillna(df["gender"].mode()[0])

    # 8. Correct dtypes + feature engineering
    df["age"] = df["age"].round().astype(int)
    df["salary"] = df["salary"].round().astype(int)
    df["join_year"] = df["join_date"].dt.year
    df["salary_band"] = pd.cut(df["salary"], bins=[0, 35000, 50000, 70000, np.inf],
                               labels=["Low", "Medium", "High", "Very High"])

    log["rows_after"] = len(df)
    return df, log

def run(raw="data/raw_data.csv", out="data/cleaned_data.csv"):
    raw_df = load(raw)
    quality_report(raw_df, "BEFORE CLEANING")
    cleaned, log = clean(raw_df)
    quality_report(cleaned, "AFTER CLEANING")
    cleaned.to_csv(out, index=False)
    print("\nCleaning log:", log)
    print(f"Cleaned dataset saved: {out}")
    return cleaned

if __name__ == "__main__":
    run()
