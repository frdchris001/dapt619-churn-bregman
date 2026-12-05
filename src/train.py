import os
import time
import joblib
import polars as pl
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from tabicl import TabICLClassifier
from cleaning import clean, load_raw

SEED = 314

df = clean(load_raw())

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

# step 1: build features X and target y
y = df["churn"].to_numpy()
X = df.drop(["customer_id", "churn"]).to_dummies(columns=TEXT_COLUMNS).to_pandas().astype(float)

# step 2: 3-fold stratified CV with shuffle=True and random_state=314
cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)

models = {
    "Logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=SEED)),
    "Gradient boosting": HistGradientBoostingClassifier(random_state=SEED),
    "TabICL": TabICLClassifier(random_state=SEED),
}

# step 3: evaluate each model and record mean AUC, std, and runtime
for name, clf in models.items():
    t0 = time.perf_counter()
    scores = cross_val_score(clf, X, y, cv=cv, scoring="roc_auc")
    elapsed = time.perf_counter() - t0
    print(f"{name:22s} | AUC: {scores.mean():.4f} +/- {scores.std():.4f} | Time: {elapsed:.2f}s")

# step 4: fit HistGradientBoostingClassifier on full data and export bundle for the app
os.makedirs("models", exist_ok=True)
chosen_model = HistGradientBoostingClassifier(random_state=SEED)
chosen_model.fit(X, y)
joblib.dump({"model": chosen_model, "columns": list(X.columns)}, "models/churn_model.joblib")
print("\nSaved models/churn_model.joblib successfully.")
