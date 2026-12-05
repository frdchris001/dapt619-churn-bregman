import polars as pl
from polars.testing import assert_frame_equal
import pytest
from cleaning import clean

@pytest.fixture
def tiny():
    return pl.DataFrame({
        "customer_id": ["C1", "C1", "C2", "C3", "C4"],
        "age": [30.0, 30.0, 0.0, 40.0, 50.0],
        "gender": ["Male", "Male", "Female", "Male", "Female"],
        "tenure_months": [10, 10, 5, 12, 8],
        "monthly_charges": [50.0, 50.0, 60.0, -25.0, 70.0],
        "total_charges": [500.0, 500.0, None, 300.0, 560.0],
        "contract_type": ["month-to-month", "month-to-month", "One year", "Two year", "Month-to-month"],
        "payment_method": ["Electronic check ", "Electronic check ", "Mailed check", "Credit card", "Bank transfer"],
        "paperless_billing": ["Yes", "Yes", "No", "Yes", "No"],
        "internet_service": ["DSL", "DSL", "Fiber optic", "No", "DSL"],
        "phone_service": ["Yes", "Yes", "Yes", "No", "Yes"],
        "online_security": ["No", "No", "Yes", "No internet service", "No"],
        "tech_support": ["No", "No", "Yes", "No internet service", "Yes"],
        "cancellation_reason": ["Price", "Price", None, None, None],
        "churn": [1, 1, 0, 0, 0],
    })

def test_removes_duplicates_and_negative_charges(tiny):
    cleaned = clean(tiny)
    assert cleaned["customer_id"].to_list() == ["C1", "C2", "C4"]

def test_fixes_ages_nulls_categories_and_leakage(tiny):
    cleaned = clean(tiny)
    assert cleaned.filter(pl.col("customer_id") == "C2")["age"].item() == 40.0
    assert cleaned.filter(pl.col("customer_id") == "C2")["total_charges"].item() == 300.0
    assert set(cleaned["contract_type"].to_list()) == {"Month-to-month", "One year"}
    assert "Electronic check" in cleaned["payment_method"].to_list()
    assert "cancellation_reason" not in cleaned.columns

def test_does_not_modify_input(tiny):
    before = tiny.clone()
    _ = clean(tiny)
    assert_frame_equal(tiny, before)
