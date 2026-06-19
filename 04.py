import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("loan.csv")

# ----------------------------
# Create FICO Score Buckets
# ----------------------------

n_buckets = 10

df["rating"] = pd.qcut(
    df["fico_score"],
    q=n_buckets,
    labels=False
)

# Lower rating = Better credit score
df["rating"] = (
    n_buckets - 1
    - df["rating"]
)

# ----------------------------
# Bucket Statistics
# ----------------------------

bucket_summary = (
    df.groupby("rating")
      .agg(
          min_fico=("fico_score", "min"),
          max_fico=("fico_score", "max"),
          borrowers=("fico_score", "count"),
          default_rate=("default", "mean")
      )
      .sort_index()
)

print(bucket_summary)

# ----------------------------
# Rating Function
# ----------------------------

boundaries = np.quantile(
    df["fico_score"],
    np.linspace(0, 1, n_buckets + 1)
)

def fico_to_rating(fico_score):

    bucket = np.digitize(
        fico_score,
        boundaries[1:-1]
    )

    rating = (
        n_buckets - 1
        - bucket
    )

    return int(rating)

# ----------------------------
# Examples
# ----------------------------

print(
    "FICO 800 -> Rating:",
    fico_to_rating(800)
)

print(
    "FICO 650 -> Rating:",
    fico_to_rating(650)
)

print(
    "FICO 500 -> Rating:",
    fico_to_rating(500)
)