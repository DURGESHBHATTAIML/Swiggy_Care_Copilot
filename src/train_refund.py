from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    roc_auc_score,
    average_precision_score,
    confusion_matrix
)

# Project folders
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "orders_clean.csv"
MODEL_DIR = ROOT / "model"
DOCS_DIR = ROOT / "docs"

MODEL_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)

# Load data
df = pd.read_csv(DATA)

target = "refund_requested"

if target not in df.columns:
    raise ValueError("refund_requested column not found")

df = df.dropna(subset=[target]).copy()

# Remove identifiers and post-outcome information
excluded = [
    target,
    "order_id",
    "customer_id",
    "order_date",
    "actual_delivery_min"
]

X = df.drop(columns=excluded, errors="ignore")

# Only use numeric and categorical fields
X = X.select_dtypes(include=["number", "object", "category", "bool"])

y = df[target].astype(int)

if y.nunique() != 2:
    raise ValueError("Target must contain two classes")

# Identify feature types
numeric = X.select_dtypes(include=["number"]).columns.tolist()
categorical = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# Preprocessing
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(
        strategy="most_frequent"
    )),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric),
    ("categorical", categorical_pipeline, categorical)
])

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=2000,
        class_weight="balanced"
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )
}

results = []
best_auc = -1
best_model = None
best_name = None

for name, estimator in models.items():

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("classifier", estimator)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)
    probabilities = pipeline.predict_proba(X_test)[:, 1]

    auc = roc_auc_score(y_test, probabilities)
    ap = average_precision_score(y_test, probabilities)

    report = classification_report(
        y_test,
        predictions,
        zero_division=0
    )

    matrix = confusion_matrix(y_test, predictions)

    results.append(
        f"## {name}\n\n"
        f"ROC-AUC: {auc:.4f}\n\n"
        f"Average Precision: {ap:.4f}\n\n"
        f"Classification Report:\n\n"
        f"```\n{report}\n```\n\n"
        f"Confusion Matrix:\n\n"
        f"```\n{matrix}\n```\n"
    )

    print(f"{name}: ROC-AUC = {auc:.4f}")

    if auc > best_auc:
        best_auc = auc
        best_model = pipeline
        best_name = name

# Save best model
joblib.dump(
    best_model,
    MODEL_DIR / "refund_model.joblib"
)

# Save report
report_text = (
    "# Refund Risk Prediction Report\n\n"
    f"Dataset rows: {len(df)}\n\n"
    f"Training rows: {len(X_train)}\n\n"
    f"Testing rows: {len(X_test)}\n\n"
    f"Target: {target}\n\n"
    f"Selected model: {best_name}\n\n"
    f"Best ROC-AUC: {best_auc:.4f}\n\n"
    "Data are synthetic. Results are not production "
    "performance estimates.\n\n"
    "Models were compared on the same held-out test set; "
    "selection on this set can make the selected score "
    "optimistic.\n\n"
    "Actual delivery time was excluded because it may "
    "not be known at prediction time.\n\n"
)

report_text += "\n\n".join(results)

(DOCS_DIR / "refund_model_report.md").write_text(
    report_text,
    encoding="utf-8"
)

print("\nPART B TRAINING COMPLETED")
print("Best model:", best_name)
print("Best ROC-AUC:", round(best_auc, 4))
print("Model saved in model/refund_model.joblib")
print("Report saved in docs/refund_model_report.md")