import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "orders_clean.csv"
OUTPUT_FILE = BASE_DIR / "docs" / "eda_findings.md"

df = pd.read_csv(INPUT_FILE)

columns = [
    "order_value_inr",
    "delivery_distance_km",
    "actual_delivery_min",
    "restaurant_rating"
]

report = [
    "# Part A - Exploratory Data Analysis",
    "",
    "Dataset: deduplicated and cleaned synthetic orders.",
    "",
    f"Total orders analysed: {len(df)}",
    ""
]


def add_table(headers, rows):
    report.append(
        "| " + " | ".join(map(str, headers)) + " |"
    )
    report.append(
        "| " + " | ".join(["---"] * len(headers)) + " |"
    )

    for row in rows:
        report.append(
            "| " + " | ".join(map(str, row)) + " |"
        )

    report.append("")


# 1. FIVE-NUMBER SUMMARY

report.append("## 1. Five-Number Summary")
report.append("")

summary_rows = []
skewness_values = {}

for col in columns:
    s = df[col].dropna()

    q1 = s.quantile(0.25)
    median = s.median()
    q3 = s.quantile(0.75)

    summary_rows.append([
        col,
        round(s.min(), 3),
        round(q1, 3),
        round(median, 3),
        round(q3, 3),
        round(s.max(), 3)
    ])

    skewness_values[col] = s.skew()

add_table(
    ["Column", "Minimum", "Q1", "Median", "Q3", "Maximum"],
    summary_rows
)

most_skewed = max(
    skewness_values,
    key=lambda x: abs(skewness_values[x])
)

skew_value = skewness_values[most_skewed]

report.append(
    f"Most skewed column: **{most_skewed}** "
    f"(skewness = {skew_value:.3f})."
)

if skew_value > 0:
    report.append(
        "Its positive skewness indicates a longer right tail, "
        "with unusually high observations."
    )
elif skew_value < 0:
    report.append(
        "Its negative skewness indicates a longer left tail, "
        "with unusually low observations."
    )
else:
    report.append(
        "Its calculated skewness is zero."
    )

report.append("")


# 2. IQR OUTLIERS

report.append("## 2. Outliers Using the 1.5 x IQR Rule")
report.append("")

outlier_rows = []

for col in columns:
    s = df[col].dropna()

    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    count = int(
        ((s < lower) | (s > upper)).sum()
    )

    outlier_rows.append([
        col,
        round(lower, 3),
        round(upper, 3),
        count
    ])

add_table(
    ["Column", "Lower Fence", "Upper Fence", "Outliers"],
    outlier_rows
)


# 3. CORRELATIONS WITH REFUND REQUESTS

report.append("## 3. Correlation With Refund Requests")
report.append("")

numeric_df = df.select_dtypes(include="number")

correlations = (
    numeric_df
    .corr()["refund_requested"]
    .drop("refund_requested")
    .dropna()
)

correlations = correlations.reindex(
    correlations.abs().sort_values(ascending=False).index
)

correlation_rows = [
    [col, round(value, 4)]
    for col, value in correlations.items()
]

add_table(
    ["Numeric Column", "Correlation"],
    correlation_rows
)

report.append(
    "Correlations are sorted by absolute strength."
)
report.append(
    "Correlation describes association, not causation."
)
report.append("")


# 4. REFUND RATES BY GROUP

report.append("## 4. Refund Rates by Category")
report.append("")

group_columns = [
    "city_tier",
    "payment_mode",
    "weather"
]

for col in group_columns:

    report.append(f"### Refund Rate by {col}")
    report.append("")

    grouped = (
        df.groupby(col, dropna=False)["refund_requested"]
        .agg(["count", "mean"])
        .reset_index()
    )

    rows = []

    for _, row in grouped.iterrows():
        rows.append([
            row[col],
            int(row["count"]),
            round(row["mean"] * 100, 2)
        ])

    add_table(
        [col, "Orders", "Refund Rate (%)"],
        rows
    )


# SAVE THE REPORT

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

OUTPUT_FILE.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY")
print("Orders analysed:", len(df))
print("Most skewed:", most_skewed)
print("Report saved:", OUTPUT_FILE)