# Data Cleaning and Exploratory Data Analysis

A simple, end-to-end data science project in Python (pandas, matplotlib, seaborn).

## Objective
Take a messy employee dataset, clean it step by step, and explore it to find patterns in salary, experience, performance and hiring.

## Project Structure
| File | Purpose |
|------|---------|
| `generate_data.py` | Creates `data/raw_data.csv` with deliberate data-quality problems |
| `data_cleaning.py` | Cleans the data -> `data/cleaned_data.csv` |
| `eda.py` | Statistics + 8 charts -> `outputs/` |
| `main.py` | Runs everything in order |
| `Data_Cleaning_and_EDA.ipynb` | Same workflow as an interactive notebook |

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Data Problems Fixed
1. Duplicate rows removed
2. Missing values imputed (median for numbers, mode for categories)
3. Inconsistent text fixed (`  SALES `, `sales`, `Sales` -> `Sales`; `M`/`male` -> `Male`)
4. Salary stored as text (`Rs. 45,000`) converted to numbers
5. Three mixed date formats parsed into one datetime column
6. Impossible values (age 999, -5, 150) removed; salary outliers capped using the IQR rule
7. New features: `join_year`, `salary_band`

## EDA Outputs (in `outputs/`)
- `eda_summary.txt`: descriptive statistics, group averages, correlations
- `charts/`: distributions, department counts, salary boxplot, experience vs salary, correlation heatmap, hiring trend, gender pie, performance by city

## Key Findings
- Salary has a weak-to-moderate positive correlation with experience (about 0.24).
- Average salary is similar across departments (roughly 49k to 53k).
- Age and performance score show almost no relationship with salary.

## Tools
Python 3, pandas, NumPy, matplotlib, seaborn
