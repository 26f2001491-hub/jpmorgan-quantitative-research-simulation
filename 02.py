import pandas as pd


def price_contract(
    injection_date,
    withdrawal_date,
    volume,
    storage_cost_per_month,
    injection_price,
    withdrawal_price
):
    """
    Calculate natural gas storage contract value.

    Parameters
    ----------
    injection_date : str
    withdrawal_date : str
    volume : float
    storage_cost_per_month : float
    injection_price : float
    withdrawal_price : float

    Returns
    -------
    float
        Net contract value
    """

    injection_date = pd.to_datetime(injection_date)
    withdrawal_date = pd.to_datetime(withdrawal_date)

    storage_months = (
        (withdrawal_date.year - injection_date.year) * 12
        + (withdrawal_date.month - injection_date.month)
    )

    purchase_cost = injection_price * volume

    revenue = withdrawal_price * volume

    storage_cost = storage_months * storage_cost_per_month

    contract_value = (
        revenue
        - purchase_cost
        - storage_cost
    )

    return round(contract_value, 2)

value = price_contract(
    injection_date="2024-01-15",
    withdrawal_date="2024-06-15",
    volume=1000,
    storage_cost_per_month=50,
    injection_price=10,
    withdrawal_price=12
)

print(f"Contract Value = {value}")