import json
import pandas as pd


def filter_rows(rows: pd.DataFrame, field: str, selection: str) -> pd.DataFrame:
    return rows if selection == "All" else rows.loc[rows[field].astype(str).eq(selection)]


def export_view(view: pd.DataFrame, settings: dict) -> tuple[str, str]:
    return view.to_csv(index=False), json.dumps(settings, indent=2, allow_nan=False)
