import pandas as pd
from scipy.interpolate import interp1d

df = pd.read_csv("Nat_Gas.csv")

df["Dates"] = pd.to_datetime(df["Dates"])

x = df["Dates"].map(pd.Timestamp.toordinal)

y = df["Prices"]

model = interp1d(
    x,
    y,
    kind="linear",
    fill_value="extrapolate"
)

def estimate_price(date_str):

    date = pd.to_datetime(date_str)

    return float(
        model(date.toordinal())
    )

print(
    estimate_price("2023-05-15")
)
monthly_avg = df.groupby(df["Dates"].dt.month)["Prices"].mean()

def forecast_price(date_str):

    date = pd.to_datetime(date_str)

    month = date.month

    return float(monthly_avg[month])

print(forecast_price("2025-01-15"))
print(forecast_price("2025-06-15"))
print(forecast_price("2025-12-15"))