import pandas as pd
from pathlib import Path

# Project locations
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DOCS_DIR = BASE_DIR / "docs"


# PART A - READ DATA

def read_orders(path):
    return pd.read_csv(path)


def read_tickets(path):
    return pd.read_csv(path)


# PART A - DATA AUDIT

def audit_orders(df):
    return {
        "shape": df.shape,
        "dtypes": df.dtypes.astype(str),
        "missing_values": df.isnull().sum(),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_summary": df.describe()
    }


# PART A - CLEAN ORDERS

def clean_orders(df):

    # Remove exact duplicates
    cleaned = df.drop_duplicates(keep="first").copy()

    # Convert order date to datetime
    cleaned["order_date"] = pd.to_datetime(
        cleaned["order_date"],
        format="%d-%m-%Y",
        errors="raise"
    )

    # Fill missing restaurant ratings using median
    rating_median = cleaned["restaurant_rating"].median()

    cleaned["restaurant_rating"] = (
        cleaned["restaurant_rating"].fillna(rating_median)
    )

    # Fill missing customer ages using rounded median
    age_median = round(cleaned["customer_age"].median())

    cleaned["customer_age"] = (
        cleaned["customer_age"].fillna(age_median)
    )

    # Calculate IQR for order values
    q1 = cleaned["order_value_inr"].quantile(0.25)
    q3 = cleaned["order_value_inr"].quantile(0.75)

    iqr = q3 - q1

    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    # Flag high-value orders without deleting them
    cleaned["is_high_value_order"] = (
        cleaned["order_value_inr"] > upper_fence
    )

    # Validate cleaned data
    assert len(cleaned) == 4000, "Expected 4000 rows"
    assert cleaned.isnull().sum().sum() == 0, \
        "Missing values remain"
    assert not cleaned["order_id"].duplicated().any(), \
        "Duplicate order IDs remain"

    return cleaned


# PART A - REPORT GENERATION

def markdown_table(headers, rows):
    lines = [
        "| " + " | ".join(map(str, headers)) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |"
    ]

    for row in rows:
        lines.append(
            "| " + " | ".join(map(str, row)) + " |"
        )

    return "\n".join(lines)


def write_audit_report(raw_df, audit, cleaned_df):

    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Part A - Data Audit Report",
        "",
        "## Raw Dataset Shape",
        "",
        f"- Rows: {audit['shape'][0]}",
        f"- Columns: {audit['shape'][1]}",
        f"- Fully duplicated rows: {audit['duplicate_rows']}",
        "",
        "## Column Data Types and Missing Values",
        ""
    ]

    rows = []

    for column in raw_df.columns:
        rows.append([
            column,
            audit["dtypes"][column],
            audit["missing_values"][column]
        ])

    lines.append(
        markdown_table(
            ["Column", "Data Type", "Missing Values"],
            rows
        )
    )

    lines.extend([
        "",
        "## Numeric Summary",
        ""
    ])

    summary = audit["numeric_summary"].round(3)

    lines.append(
        markdown_table(
            ["Statistic"] + list(summary.columns),
            [
                [index] + list(summary.loc[index])
                for index in summary.index
            ]
        )
    )

    lines.extend([
        "",
        "## Cleaning Decisions",
        "",
        "1. Exact duplicate rows were removed, keeping the first occurrence.",
        "2. Order dates were converted to datetime using YYYY-MM-DD format.",
        "3. Missing restaurant ratings were replaced using the column median.",
        "   The median is less sensitive to extreme observations than the mean.",
        "4. Missing customer ages were replaced using the rounded median.",
        "   Rounding retains whole-number ages.",
        "5. High-value orders were flagged using the upper 1.5 x IQR fence.",
        "   They were retained because unusually expensive orders may",
        "   contain useful information for refund-risk prediction.",
        "",
        "## Limitations",
        "",
        "Cleaning statistics were calculated using all rows,",
        "as permitted by the assignment.",
        "This is a known simplification because the future test",
        "set contributes to the cleaning statistics.",
        "Scaling will be fitted inside the Part B modelling pipeline.",
        "",
        "## Final Validation",
        "",
        f"- Cleaned rows: {len(cleaned_df)}",
        f"- Missing values: {cleaned_df.isnull().sum().sum()}",
        f"- Duplicate order IDs: {cleaned_df['order_id'].duplicated().sum()}",
        f"- High-value orders flagged: {cleaned_df['is_high_value_order'].sum()}",
        ""
    ])

    report_path = DOCS_DIR / "data_audit.md"

    report_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("Audit report created:", report_path)


# MAIN EXECUTION

if __name__ == "__main__":

    orders = read_orders(RAW_DIR / "orders.csv")
    tickets = read_tickets(RAW_DIR / "tickets.csv")

    print("Raw orders:", orders.shape)
    print("Raw tickets:", tickets.shape)

    audit = audit_orders(orders)

    print("Duplicate rows:", audit["duplicate_rows"])
    print("Missing values:")
    print(audit["missing_values"])

    cleaned_orders = clean_orders(orders)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_path = PROCESSED_DIR / "orders_clean.csv"

    cleaned_orders.to_csv(output_path, index=False)

    write_audit_report(orders, audit, cleaned_orders)

    print("\nDATA CLEANING COMPLETED")
    print("Cleaned rows:", len(cleaned_orders))
    print("Missing values:", cleaned_orders.isnull().sum().sum())
    print("Duplicate IDs:", cleaned_orders["order_id"].duplicated().sum())
    print("High-value orders:", cleaned_orders["is_high_value_order"].sum())