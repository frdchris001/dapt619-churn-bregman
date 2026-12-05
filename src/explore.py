import polars as pl
from cleaning import clean, load_raw

df = clean(load_raw())

# step 1: churn rate by contract type
by_contract = (
    df.group_by("contract_type")
    .agg(
        customers=pl.len(),
        churn_rate=(pl.col("churn").mean() * 100).round(2),
    )
    .sort("churn_rate", descending=True)
)
print("=== Churn Rate by Contract Type ===")
print(by_contract)

# step 2: retention team question - churn rate by contract type & internet service
by_contract_internet = (
    df.group_by(["contract_type", "internet_service"])
    .agg(
        customers=pl.len(),
        avg_monthly=pl.col("monthly_charges").mean().round(2),
        churn_rate=(pl.col("churn").mean() * 100).round(2),
    )
    .sort("churn_rate", descending=True)
)
print("\n=== Churn Rate by Contract Type & Internet Service ===")
print(by_contract_internet)

# step 3: lazy query with pl.scan_csv and .explain()
q = (
    pl.scan_csv("data/raw/churn_raw.csv")
    .filter(pl.col("monthly_charges") > 0)
    .with_columns(
        pl.col("contract_type")
        .str.strip_chars()
        .str.to_lowercase()
        .replace({
            "month-to-month": "Month-to-month",
            "one year": "One year",
            "two year": "Two year",
        })
    )
    .group_by("contract_type")
    .agg(
        customers=pl.len(),
        churn_rate=(pl.col("churn").mean() * 100).round(2),
    )
    .sort("churn_rate", descending=True)
)
print("\n=== Lazy Query Plan ===")
print(q.explain())
