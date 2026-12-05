import gradio as gr
import joblib
import polars as pl

bundle = joblib.load("models/churn_model.joblib")
model, columns = bundle["model"], bundle["columns"]

TEXT_COLUMNS = [
    "gender",
    "contract_type",
    "payment_method",
    "paperless_billing",
    "internet_service",
    "phone_service",
    "online_security",
    "tech_support",
]


def predict(age, tenure, monthly, contract, payment, internet, security, support, paperless, gender, phone):
    if monthly is None or monthly <= 0:
        raise gr.Error("Monthly charges must be greater than $0.00.")
    if tenure is None or tenure < 0:
        raise gr.Error("Tenure cannot be negative.")
    if age is None or age < 18 or age > 110:
        raise gr.Error("Customer age must be between 18 and 110.")

    no_internet = internet == "No"
    row = pl.DataFrame({
        "age": [age],
        "tenure_months": [tenure],
        "monthly_charges": [monthly],
        "total_charges": [tenure * monthly],
        "gender": [gender],
        "contract_type": [contract],
        "payment_method": [payment],
        "paperless_billing": [paperless],
        "internet_service": [internet],
        "phone_service": [phone],
        "online_security": ["No internet service" if no_internet else security],
        "tech_support": ["No internet service" if no_internet else support],
    })
    X = row.to_dummies(columns=TEXT_COLUMNS).to_pandas().reindex(columns=columns, fill_value=0).astype(float)
    prob = model.predict_proba(X)[0, 1]
    risk = "HIGH RISK" if prob >= 0.50 else ("MODERATE RISK" if prob >= 0.25 else "LOW RISK")
    return f"Churn probability: {prob:.1%} ({risk})"


inputs = [
    gr.Slider(18, 90, value=35, step=1, label="Age"),
    gr.Slider(0, 72, value=6, step=1, label="Tenure (months)"),
    gr.Number(value=85, label="Monthly charges ($)"),
    gr.Dropdown(["Month-to-month", "One year", "Two year"], value="Month-to-month", label="Contract"),
    gr.Dropdown(["Electronic check", "Mailed check", "Bank transfer", "Credit card"], value="Electronic check", label="Payment method"),
    gr.Dropdown(["DSL", "Fiber optic", "No"], value="Fiber optic", label="Internet service"),
    gr.Radio(["Yes", "No"], value="No", label="Online security"),
    gr.Radio(["Yes", "No"], value="No", label="Tech support"),
    gr.Radio(["Yes", "No"], value="Yes", label="Paperless billing"),
    gr.Radio(["Male", "Female"], value="Female", label="Gender"),
    gr.Radio(["Yes", "No"], value="Yes", label="Phone service"),
]

demo = gr.Interface(
    fn=predict,
    inputs=inputs,
    outputs="text",
    title="Customer Churn Risk Predictor (Retention Team)",
    description="Enter customer account details to estimate churn probability.",
)

if __name__ == "__main__":
    demo.launch()
