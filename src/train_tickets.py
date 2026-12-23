from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Project paths
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "raw" / "tickets.csv"
MODEL_DIR = ROOT / "model"
DOCS_DIR = ROOT / "docs"

MODEL_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

required_columns = ["ticket_text", "category"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Remove missing and empty records
df = df.dropna(subset=required_columns).copy()

df["ticket_text"] = df["ticket_text"].astype(str).str.strip()
df["category"] = df["category"].astype(str).str.strip()

df = df[
    (df["ticket_text"] != "") &
    (df["category"] != "")
]

# Remove duplicate ticket texts to reduce leakage
df = df.drop_duplicates(subset=["ticket_text"])

X = df["ticket_text"]
y = df["category"]

if y.nunique() < 2:
    raise ValueError("At least two ticket categories are required")

if y.value_counts().min() < 2:
    raise ValueError(
        "Each category needs at least two examples"
    )

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create classification pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            max_features=10000,
            ngram_range=(1, 2),
            min_df=1
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        )
    )
])

# Train model
print("Training ticket classification model...")

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, predictions)

macro_f1 = f1_score(
    y_test,
    predictions,
    average="macro",
    zero_division=0
)

weighted_f1 = f1_score(
    y_test,
    predictions,
    average="weighted",
    zero_division=0
)

report = classification_report(
    y_test,
    predictions,
    zero_division=0
)

labels = sorted(y.unique())
matrix = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

# Save trained model
model_path = MODEL_DIR / "ticket_classifier.joblib"

joblib.dump(model, model_path)

# Create Markdown report
report_text = (
    "# Part C: Ticket Classification Report\n\n"
    f"Total usable tickets: {len(df)}\n\n"
    f"Training tickets: {len(X_train)}\n\n"
    f"Testing tickets: {len(X_test)}\n\n"
    f"Number of categories: {y.nunique()}\n\n"
    "## Method\n\n"
    "TF-IDF with Logistic Regression.\n\n"
    "Duplicate ticket texts were removed before splitting.\n\n"
    "## Evaluation\n\n"
    f"Accuracy: {accuracy:.4f}\n\n"
    f"Macro F1: {macro_f1:.4f}\n\n"
    f"Weighted F1: {weighted_f1:.4f}\n\n"
    "## Classification Report\n\n"
    f"```\n{report}\n```\n\n"
    "## Confusion Matrix\n\n"
    f"Labels: {labels}\n\n"
    f"```\n{matrix}\n```\n\n"
    "## Limitations\n\n"
    "The dataset is synthetic. Results do not establish "
    "real-world accuracy.\n"
)

report_path = DOCS_DIR / "ticket_classification_report.md"

report_path.write_text(
    report_text,
    encoding="utf-8"
)

print("\nPART C TRAINING COMPLETED")
print("Accuracy:", round(accuracy, 4))
print("Macro F1:", round(macro_f1, 4))
print("Weighted F1:", round(weighted_f1, 4))
print("Model saved:", model_path)
print("Report saved:", report_path)

sample = ["My food delivery is very late"]
prediction = model.predict(sample)[0]

print("\nExample ticket:", sample[0])
print("Predicted category:", prediction)