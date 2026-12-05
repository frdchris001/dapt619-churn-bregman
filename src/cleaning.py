import polars as pl

def load_raw(path="data/raw/churn_raw.csv"):
    return pl.read_csv(path)

def clean(df: pl.DataFrame) -> pl.DataFrame:
    out = df.with_columns(
        pl.col("payment_method").str.strip_chars(),
        pl.col("contract_type")
        .str.strip_chars()
        .str.to_lowercase()
        .replace({
            "month-to-month": "Month-to-month",
            "one year": "One year",
            "two year": "Two year",
        }),
    )
    out = out.unique(subset=["customer_id"], keep="first", maintain_order=True)
    valid_median_age = out.filter((pl.col("age") >= 18) & (pl.col("age") <= 110))["age"].median()
    out = out.with_columns(
        pl.when((pl.col("age") < 18) | (pl.col("age") > 110))
        .then(valid_median_age)
        .otherwise(pl.col("age"))
        .alias("age")
    )
    out = out.filter(pl.col("monthly_charges") > 0)
    out = out.with_columns(
        pl.col("total_charges").fill_null(pl.col("tenure_months") * pl.col("monthly_charges"))
    )
    if "cancellation_reason" in out.columns:
        out = out.drop("cancellation_reason")
    return out
