import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")
CH = "outputs/charts"
os.makedirs(CH, exist_ok=True)

def save(name):
    plt.tight_layout()
    os.makedirs(CH, exist_ok=True)
    plt.savefig(f"{CH}/{name}.png", dpi=120)
    plt.close()

def run(path="data/cleaned_data.csv"):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    df = pd.read_csv(path, parse_dates=["join_date"])
    lines = []
    out = lines.append

    out("EDA SUMMARY\n" + "=" * 55)
    out(f"Shape: {df.shape}\n")
    out("Descriptive statistics:\n" + df.describe().round(2).to_string())
    out("\nAverage salary by department:\n" +
        df.groupby("department")["salary"].mean().round(0).sort_values(ascending=False).to_string())
    out("\nAverage salary by gender:\n" + df.groupby("gender")["salary"].mean().round(0).to_string())
    out("\nAverage performance by department:\n" +
        df.groupby("department")["performance_score"].mean().round(2).to_string())
    corr = df[["age", "experience_years", "salary", "performance_score"]].corr()
    out("\nCorrelation matrix:\n" + corr.round(2).to_string())
    out(f"\nSalary vs experience correlation: {corr.loc['experience_years', 'salary']:.2f}")

    # 1 Distributions
    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    for a, c, col in zip(ax, ["age", "salary", "experience_years"], ["#4C72B0", "#55A868", "#C44E52"]):
        sns.histplot(df[c], kde=True, ax=a, color=col)
        a.set_title(f"Distribution of {c}")
    save("01_distributions")

    # 2 Department counts
    plt.figure(figsize=(8, 4.5))
    order = df["department"].value_counts().index
    sns.countplot(data=df, y="department", order=order, hue="department", legend=False, palette="viridis")
    plt.title("Employees per Department")
    save("02_department_count")

    # 3 Salary by department
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x="department", y="salary", hue="department", legend=False, palette="Set2")
    plt.title("Salary by Department")
    save("03_salary_by_department")

    # 4 Experience vs salary
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="experience_years", y="salary", hue="department", alpha=.7)
    sns.regplot(data=df, x="experience_years", y="salary", scatter=False, color="black")
    plt.title("Experience vs Salary")
    save("04_experience_vs_salary")

    # 5 Correlation heatmap
    plt.figure(figsize=(6, 5))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
    plt.title("Correlation Heatmap")
    save("05_correlation_heatmap")

    # 6 Hiring trend
    plt.figure(figsize=(8, 4.5))
    df["join_year"].value_counts().sort_index().plot(marker="o", color="#8172B2")
    plt.title("Hiring Trend by Year"); plt.xlabel("Year"); plt.ylabel("Employees joined")
    save("06_hiring_trend")

    # 7 Gender share
    plt.figure(figsize=(5, 5))
    df["gender"].value_counts().plot.pie(autopct="%1.1f%%", colors=["#4C72B0", "#DD8452"])
    plt.ylabel(""); plt.title("Gender Distribution")
    save("07_gender_pie")

    # 8 Performance by city
    plt.figure(figsize=(8, 4.5))
    sns.barplot(data=df, x="city", y="performance_score", hue="city", legend=False, palette="mako")
    plt.title("Average Performance Score by City"); plt.xticks(rotation=20)
    save("08_performance_by_city")

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/eda_summary.txt", "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))
    print(f"\n8 charts saved in {CH}/ and summary saved to outputs/eda_summary.txt")

if __name__ == "__main__":
    run()
