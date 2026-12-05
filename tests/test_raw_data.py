import polars as pl
import pytest

@pytest.fixture
def raw():
    return pl.read_csv("data/raw/churn_raw.csv")

def test_churn_is_binary(raw):
    assert set(raw["churn"].unique()) <= {0, 1}

def test_customer_id_unique(raw):
    n = raw["customer_id"].is_duplicated().sum()
    assert n == 0, f"{n} rows share a customer_id"

def test_ages_plausible(raw):
    bad = raw.filter((pl.col("age") < 18) | (pl.col("age") > 110)).height
    assert bad == 0, f"{bad} rows have implausible ages outside [18, 110]"

def test_monthly_charges_positive(raw):
    bad = raw.filter(pl.col("monthly_charges") <= 0).height
    assert bad == 0, f"{bad} rows have non-positive monthly_charges"

def test_total_charges_no_nulls(raw):
    bad = raw["total_charges"].null_count()
    assert bad == 0, f"{bad} rows have null total_charges"

@pytest.mark.parametrize("col, allowed", [
    ("gender", {"Male", "Female"}),
    ("contract_type", {"Month-to-month", "One year", "Two year"}),
    ("payment_method", {"Electronic check", "Mailed check", "Bank transfer", "Credit card"}),
    ("paperless_billing", {"Yes", "No"}),
    ("internet_service", {"DSL", "Fiber optic", "No"}),
    ("phone_service", {"Yes", "No"}),
    ("online_security", {"Yes", "No", "No internet service"}),
    ("tech_support", {"Yes", "No", "No internet service"}),
])
def test_category_labels(raw, col, allowed):
    unexpected = set(raw[col].drop_nulls().unique()) - allowed
    assert not unexpected, f"{col} has unexpected labels: {unexpected}"

def test_no_leakage_column(raw):
    assert "cancellation_reason" not in raw.columns, "cancellation_reason leaks target"
