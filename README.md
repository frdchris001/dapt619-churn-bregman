# Customer churn: Chris Bregman

DAPT 619 · Fall 2026 homework. Instructions: `class-material/HW_instructions.md` in the course repo.

## How to run

```bash
git clone [https://github.com/frdchris001/dapt619-churn-bregman.git](https://github.com/frdchris001/dapt619-churn-bregman.git)
cd dapt619-churn-bregman
conda create -n churn python=3.12
conda activate churn
pip install -r requirements.txt
pytest -v
python src/app.py
```

Expected: the tests in `tests/test_raw_data.py` that check for the problems below **fail** on the raw file (one per issue); every test in `tests/test_cleaning.py` passes.

## 1. Data issues

| # | Problem | Rows affected | How you found it | What you did about it, and why |
|---|---|---|---|---|
| 1 | Duplicate `customer_id` records | 40 rows (20 duplicate pairs) | `df["customer_id"].is_duplicated().sum()` across 3,020 rows (`CUST_00001`-`CUST_03000`) | Deduplicated on `customer_id` keeping the first record (`keep="first"`) so each customer is weighted once. |
| 2 | Implausible ages (`age < 18`) | 35 rows | `df.describe()` showing `min(age) = 0.0` | Replaced ages outside `[18, 110]` with the valid median age (`49.0`) to preserve valid billing records. |
| 3 | Non-positive `monthly_charges` | 4 rows | `df.describe()` showing `min(monthly_charges) = -109.26` | Dropped rows with `monthly_charges <= 0` because negative recurring rates are corrupted records. |
| 4 | Missing `total_charges` | 42 rows | `df.null_count()` on `churn_raw.csv` | Imputed `total_charges` as `tenure_months * monthly_charges` so models do not fail on nulls. |
| 5 | Inconsistent `contract_type` casing | 40 rows | `df["contract_type"].value_counts()` showing `"month-to-month"` vs `"Month-to-month"` | Stripped whitespace and normalized casing to `"Month-to-month"`, `"One year"`, and `"Two year"`. |
| 6 | Trailing whitespace in `payment_method` | 31 rows | `df["payment_method"].value_counts()` showing `"Electronic check "` | Applied `.str.strip_chars()` to `payment_method` so trailing spaces merge cleanly. |
| 7 | Post-outcome leakage (`cancellation_reason`) | 877 rows (all churned rows) | `df["cancellation_reason"].value_counts()` populated only when `churn == 1` | Dropped `cancellation_reason` in `clean()` because it is unavailable at prediction time. |

Final `pytest -v` output:

```
============================= test session starts =============================
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Chris\anaconda3\envs\churn\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Chris\dapt619-churn-bregman
configfile: pyproject.toml
plugins: anyio-4.16.0
collecting ... collected 17 items

tests/test_cleaning.py::test_removes_duplicates_and_negative_charges PASSED [  5%]
tests/test_cleaning.py::test_fixes_ages_nulls_categories_and_leakage PASSED [ 11%]
tests/test_cleaning.py::test_does_not_modify_input PASSED                [ 17%]
tests/test_raw_data.py::test_churn_is_binary PASSED                      [ 23%]
tests/test_raw_data.py::test_customer_id_unique FAILED                   [ 29%]
tests/test_raw_data.py::test_ages_plausible FAILED                       [ 35%]
tests/test_raw_data.py::test_monthly_charges_positive FAILED             [ 41%]
tests/test_raw_data.py::test_total_charges_no_nulls FAILED               [ 47%]
tests/test_raw_data.py::test_category_labels[gender-allowed0] PASSED     [ 52%]
tests/test_raw_data.py::test_category_labels[contract_type-allowed1] FAILED [ 58%]
tests/test_raw_data.py::test_category_labels[payment_method-allowed2] FAILED [ 64%]
tests/test_raw_data.py::test_category_labels[paperless_billing-allowed3] PASSED [ 70%]
tests/test_raw_data.py::test_category_labels[internet_service-allowed4] PASSED [ 76%]
tests/test_raw_data.py::test_category_labels[phone_service-allowed5] PASSED [ 82%]
tests/test_raw_data.py::test_category_labels[online_security-allowed6] PASSED [ 88%]
tests/test_raw_data.py::test_category_labels[tech_support-allowed7] PASSED [ 94%]
tests/test_raw_data.py::test_no_leakage_column FAILED                    [100%]

================================== FAILURES ===================================
___________________________ test_customer_id_unique ___________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_customer_id_unique(raw):
        n = raw["customer_id"].is_duplicated().sum()
>       assert n == 0, f"{n} rows share a customer_id"
E       AssertionError: 40 rows share a customer_id
E       assert 40 == 0

tests\test_raw_data.py:13: AssertionError
_____________________________ test_ages_plausible _____________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_ages_plausible(raw):
        bad = raw.filter((pl.col("age") < 18) | (pl.col("age") > 110)).height
>       assert bad == 0, f"{bad} rows have implausible ages outside [18, 110]"
E       AssertionError: 35 rows have implausible ages outside [18, 110]
E       assert 35 == 0

tests\test_raw_data.py:17: AssertionError
________________________ test_monthly_charges_positive ________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_monthly_charges_positive(raw):
        bad = raw.filter(pl.col("monthly_charges") <= 0).height
>       assert bad == 0, f"{bad} rows have non-positive monthly_charges"
E       AssertionError: 4 rows have non-positive monthly_charges
E       assert 4 == 0

tests\test_raw_data.py:21: AssertionError
_________________________ test_total_charges_no_nulls _________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_total_charges_no_nulls(raw):
        bad = raw["total_charges"].null_count()
>       assert bad == 0, f"{bad} rows have null total_charges"
E       AssertionError: 42 rows have null total_charges
E       assert 42 == 0

tests\test_raw_data.py:25: AssertionError
________________ test_category_labels[contract_type-allowed1] _________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518
col = 'contract_type', allowed = {'Month-to-month', 'One year', 'Two year'}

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
>       assert not unexpected, f"{col} has unexpected labels: {unexpected}"
E       AssertionError: contract_type has unexpected labels: {'month-to-month'}
E       assert not {'month-to-month'}

tests\test_raw_data.py:39: AssertionError
________________ test_category_labels[payment_method-allowed2] ________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518
col = 'payment_method'
allowed = {'Bank transfer', 'Credit card', 'Electronic check', 'Mailed check'}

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
>       assert not unexpected, f"{col} has unexpected labels: {unexpected}"
E       AssertionError: payment_method has unexpected labels: {'Electronic check '}
E       assert not {'Electronic check '}

tests\test_raw_data.py:39: AssertionError
___________________________ test_no_leakage_column ____________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_no_leakage_column(raw):
>       assert "cancellation_reason" not in raw.columns, "cancellation_reason leaks target"
E       AssertionError: cancellation_reason leaks target
E       assert 'cancellation_reason' not in ['customer_id', 'age', 'gender', 'tenure_months', 'contract_type', 'payment_method', ...]
E        +  where ['customer_id', 'age', 'gender', 'tenure_months', 'contract_type', 'payment_method', ...] = shape: (3_020, 15)\\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510\\n\u2502 customer_id \u2506 age \u2506 gender \u2506 tenure_month \u2506 \u2026 \u2506 monthly_char \u2506 total_charg \u2506 cancellatio \u2506 churn \u2502\\n\u2502 ---         \u2506 --- \u2506 ---    \u2506 s            \u2506   \u2506 ges          \u2506 es          \u2506 n_reason    \u2506 ---   \u2502\\n\u2502 str         \u2506 i64 \u2506 str    \u2506 ---          \u2506   \u2506 ---          \u2506 ---         \u2506 ---         \u2506 i64   \u2502\\n\u2502             \u2506     \u2506        \u2506 i64          \u2506   \u2506 f64          \u2506 f64         \u2506 str         \u2506       \u2502\\n\u255e\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u256a\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2561\\n\u2502 CUST_02102  \u2506 52  \u2506 Female \u2506 27           \u2506 \u2026 \u2506 49.63        \u2506 1425.16     \u2506 null        \u2506 0     \u2502\\n\u2502 CUST_02680  \u2506 36  \u2506 Male   \u2506 1            \u2506 \u2026 \u2506 46.27        \u2506 48.63       \u2506 Moved       \u2506 1     \u2502\\n\u2502 CUST_01043  \u2506 67  \u2506 Female \u2506 51           \u2506 \u2026 \u2506 96.08        \u2506 4957.42     \u2506 null        \u2506 0     \u2502\\n\u2502 CUST_00898  \u2506 77  \u2506 Female \u2506 34           \u2506 \u2026 \u2506 84.63        \u2506 2921.33     \u2506 Price       \u2506 1     \u2502\\n\u2502 CUST_01851  \u2506 47  \u2506 Male   \u2506 15           \u2506 \u2026 \u2506 82.09        \u2506 1183.91     \u2506 null        \u2506 0     \u2502\\n\u2502 \u2026           \u2506 \u2026   \u2506 \u2026      \u2506 \u2026            \u2506 \u2026 \u2506 \u2026            \u2506 \u2026           \u2506 \u2026           \u2506 \u2026     \u2502\\n\u2502 CUST_01067  \u2506 46  \u2506 Female \u2506 8            \u2506 \u2026 \u2506 95.39        \u2506 716.61      \u2506 Competitor  \u2506 1     \u2502\\n\u2502             \u2506     \u2506        \u2506              \u2506   \u2506              \u2506             \u2506 offer       \u2506       \u2502\\n\u2502 CUST_02903  \u2506 40  \u2506 Male   \u2506 36           \u2506 \u2026 \u2506 98.1         \u2506 3523.13     \u2506 null        \u2506 0     \u2502\\n\u2502 CUST_01972  \u2506 39  \u2506 Female \u2506 61           \u2506 \u2026 \u2506 106.32       \u2506 6668.71     \u2506 null        \u2506 0     \u2502\\n\u2502 CUST_01646  \u2506 19  \u2506 Male   \u2506 16           \u2506 \u2026 \u2506 81.94        \u2506 1329.52     \u2506 Moved       \u2506 1     \u2502\\n\u2502 CUST_02569  \u2506 59  \u2506 Male   \u2506 1            \u2506 \u2026 \u2506 79.55        \u2506 75.76       \u2506 Other       \u2506 1     \u2502\\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518.columns

tests\test_raw_data.py:42: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_raw_data.py::test_customer_id_unique - AssertionError: 40 r...
FAILED tests/test_raw_data.py::test_ages_plausible - AssertionError: 35 rows ...
FAILED tests/test_raw_data.py::test_monthly_charges_positive - AssertionError...
FAILED tests/test_raw_data.py::test_total_charges_no_nulls - AssertionError: ...
FAILED tests/test_raw_data.py::test_category_labels[contract_type-allowed1]
FAILED tests/test_raw_data.py::test_category_labels[payment_method-allowed2]
FAILED tests/test_raw_data.py::test_no_leakage_column - AssertionError: cance...
======================== 7 failed, 10 passed in 1.22s =========================
```

## 2. What drives churn?

### Churn rate by contract type

| Contract type | Customers | Churn rate (%) |
|---|---:|---:|
| Month-to-month | 1,636 | 43.89% |
| One year | 741 | 14.84% |
| Two year | 619 | 6.95% |

Month-to-month customers churn at **43.89%**, nearly **3x** the rate of One-year contracts (**14.84%**) and more than **6x** the rate of Two-year contracts (**6.95%**).

### My question: How does churn vary across contract type and internet service tier?

| Contract type | Internet service | Customers | Avg monthly charges ($) | Churn rate (%) |
|---|---|---:|---:|---:|
| Month-to-month | Fiber optic | 694 | $88.80 | 66.14% |
| Month-to-month | No | 338 | $34.81 | 28.70% |
| Month-to-month | DSL | 604 | $63.93 | 26.82% |
| One year | Fiber optic | 305 | $88.47 | 20.98% |
| Two year | Fiber optic | 285 | $88.24 | 12.28% |
| One year | No | 157 | $34.30 | 12.10% |
| One year | DSL | 279 | $65.03 | 9.68% |
| Two year | DSL | 206 | $63.18 | 2.43% |
| Two year | No | 128 | $34.16 | 2.34% |

**Takeaway for the retention team:** Month-to-month **Fiber optic** subscribers are the highest-risk segment (**66.14%** churn; 459 of 694 customers) while paying the highest average monthly bill (**$88.80/mo**). Targeting annual contract upgrade incentives or bundled security/tech-support discounts to Month-to-month Fiber optic accounts addresses the single largest driver of churn.

### Lazy query plan

```
SORT BY [descending: [true]] [col("churn_rate")]
  AGGREGATE[maintain_order: false]
    [len().alias("customers"), ((col("churn").mean() * 100.0)).round().alias("churn_rate")] BY [col("contract_type")]
  FROM
    WITH_COLUMNS:
    [col("contract_type").str.strip_chars([null]).str.to_lowercase().replace([["month-to-month", "one year", "two year"], ["Month-to-month", "One year", "Two year"]])]
    simple pi 2/2 ["contract_type", "churn"]
      Csv SCAN [data/raw/churn_raw.csv]
      PROJECT 3/15 COLUMNS
      SELECTION: col("monthly_charges") > 0.0
      ESTIMATED ROWS: 2482
```

What Polars optimized:
* **Projection pushdown (`PROJECT 3/15 COLUMNS`):** Polars read only the 3 columns needed (`contract_type`, `monthly_charges`, and `churn`) from `churn_raw.csv`, skipping the other 12 columns.
* **Predicate pushdown (`SELECTION: col("monthly_charges") > 0.0`):** Polars pushed the `monthly_charges > 0` filter into the CSV scan so invalid rows are discarded before string normalization and aggregation.

## 3. Model comparison

| Model | CV AUC (mean +/- sd) | Time |
|---|---:|---:|
| Logistic regression | 0.8338 +/- 0.0028 | 0.20s |
| Gradient boosting | 0.8038 +/- 0.0022 | 1.50s |
| TabICL | 0.8399 +/- 0.0058 | 95.42s |

Which model I would deploy, and why:

I would deploy **Logistic regression** (with `StandardScaler`) in production. It achieved nearly identical 3-fold CV ROC-AUC to TabICL (**0.8338** vs **0.8399**, within 0.0061 AUC) while running **477x faster** (**0.20s** vs **95.42s** on CPU), outperformed HistGradientBoosting (**0.8038**) by **+0.0300 AUC**, requires zero GPU or 110 MB foundation-model checkpoint downloads, and provides directly interpretable coefficients for the retention team.

## 4. App

![A prediction](screenshots/prediction.png)
![The error message for bad input](screenshots/error.png)
