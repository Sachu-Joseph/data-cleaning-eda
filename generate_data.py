import numpy as np
import pandas as pd
RNG = np.random.default_rng(42)
N = 500
def generate(path="data/raw_data.csv"):
    departments = ["Sales", "HR", "IT", "Finance", "Operations", "Marketing"]
    cities = ["Chennai", "Salem", "Erode", "Coimbatore", "Madurai", "Bangalore"]
    genders = ["Male", "Female"]

    df = pd.DataFrame({
        "employee_id": np.arange(1001, 1001 + N),
        "name": [f"Employee {i}" for i in range(1, N + 1)],
        "age": RNG.integers(21, 60, N).astype(float),
        "gender": RNG.choice(genders, N),
        "department": RNG.choice(departments, N),
        "city": RNG.choice(cities, N),
        "join_date": pd.to_datetime("2015-01-01") + pd.to_timedelta(RNG.integers(0, 3600, N), unit="D"),
        "experience_years": np.round(RNG.uniform(0, 30, N), 1),
        "salary": np.round(RNG.normal(45000, 12000, N), -2),
        "performance_score": np.round(RNG.uniform(1, 5, N), 1),
    })
    # Salary loosely depends on experience
    df["salary"] = (df["salary"] + df["experience_years"] * 800).round(-2)

    # ---- inject mess ----
    for col, frac in [("age", .06), ("salary", .08), ("performance_score", .05), ("city", .04)]:
        df.loc[df.sample(frac=frac, random_state=1).index, col] = np.nan

    df["department"] = df["department"].apply(
        lambda x: RNG.choice([x, x.upper(), x.lower(), f"  {x} "], p=[.6, .15, .15, .1]))
    df["gender"] = df["gender"].apply(lambda x: RNG.choice([x, x[0], x.lower()], p=[.7, .15, .15]))

    # mixed date formats
    d = df["join_date"].dt
    df["join_date"] = [
        dt.strftime(RNG.choice(["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"]))
        for dt in df["join_date"]
    ]

    # salary as text with symbols in some rows
    df["salary"] = df["salary"].astype(object)
    idx = df.sample(frac=.1, random_state=2).index
    df.loc[idx, "salary"] = df.loc[idx, "salary"].apply(
        lambda v: v if pd.isna(v) else f"Rs. {int(v):,}")

    # outliers / impossible values
    df.loc[[10, 77, 200], "age"] = [150, -5, 999]
    df.loc[[15, 99], "salary"] = [9_999_999, 1_000_000]
    df.loc[[30], "experience_years"] = 60

    # duplicates
    df = pd.concat([df, df.sample(15, random_state=3)], ignore_index=True)

    df.to_csv(path, index=False)
    print(f"Raw dataset created: {path}  shape={df.shape}")
    return df

if __name__ == "__main__":
    generate()
