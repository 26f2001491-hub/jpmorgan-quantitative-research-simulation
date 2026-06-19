import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# ==========================
# Load Data
# ==========================

df = pd.read_csv("loan.csv")

# ==========================
# Features and Target
# ==========================

X = df.drop(
    columns=["customer_id", "default"]
)

y = df["default"]

# ==========================
# Train Test Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# Train Model
# ==========================

model = LogisticRegression(
    max_iter=1000
)

model.fit(
    X_train,
    y_train
)

# ==========================
# Model Evaluation
# ==========================

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(f"Model Accuracy: {accuracy:.4f}")

# ==========================
# Expected Loss Function
# ==========================

def calculate_expected_loss(
    credit_lines_outstanding,
    loan_amt_outstanding,
    total_debt_outstanding,
    income,
    years_employed,
    fico_score,
    recovery_rate=0.10
):
    
    borrower = pd.DataFrame({
        "credit_lines_outstanding": [credit_lines_outstanding],
        "loan_amt_outstanding": [loan_amt_outstanding],
        "total_debt_outstanding": [total_debt_outstanding],
        "income": [income],
        "years_employed": [years_employed],
        "fico_score": [fico_score]
    })

    # Probability of Default
    pd_default = model.predict_proba(
        borrower
    )[0][1]

    # Loss Given Default
    lgd = 1 - recovery_rate

    # Expected Loss
    expected_loss = (
        pd_default
        * loan_amt_outstanding
        * lgd
    )

    return {
        "Probability_of_Default": round(pd_default, 4),
        "Expected_Loss": round(expected_loss, 2)
    }


# ==========================
# Example
# ==========================

result = calculate_expected_loss(
    credit_lines_outstanding=3,
    loan_amt_outstanding=50000,
    total_debt_outstanding=80000,
    income=70000,
    years_employed=5,
    fico_score=650
)

print(result)