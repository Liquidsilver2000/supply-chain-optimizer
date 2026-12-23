import pandas as pd


def metrics(plan: pd.DataFrame, penalty: float) -> dict:
    shipped = plan.units.sum()
    demand = plan.groupby("zone").demand.first().sum()
    return {
        "Fill (%)": 100 * shipped / demand if demand else 100.0,
        "Freight ($)": plan.freight.sum(),
        "Shortage penalty ($)": (demand - shipped) * penalty,
    }
