import pandas as pd


def prepare(routes: pd.DataFrame) -> pd.DataFrame:
    if (
        routes.empty
        or routes.isna().any().any()
        or routes.duplicated(["plant", "warehouse", "zone"]).any()
    ):
        raise ValueError("Each complete route requires a unique plant, warehouse and zone.")
    if (routes.select_dtypes("number") < 0).any().any():
        raise ValueError("Network costs and capacities must be nonnegative.")
    for node, field in [("plant", "supply"), ("warehouse", "capacity"), ("zone", "demand")]:
        if routes.groupby(node)[field].nunique().gt(1).any():
            raise ValueError(f"Inconsistent {field} for {node}")
    return routes.assign(unit_cost=routes.inbound_rate + routes.outbound_rate)
