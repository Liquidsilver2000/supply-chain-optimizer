import numpy as np
import pandas as pd
from scipy.optimize import linprog
from src.evaluation import metrics

PENALTY = 60.0


def allocate(routes: pd.DataFrame, greedy: bool = False) -> pd.DataFrame:
    """Path variables carry the same units over both legs of each shipment."""
    d = routes.reset_index(drop=True)
    limits = [
        d.groupby(node)[name].first()
        for node, name in [("plant", "supply"), ("warehouse", "capacity"), ("zone", "demand")]
    ]
    if greedy:
        supply, capacity, demand = [s.to_dict() for s in limits]
        flow = np.zeros(len(d))
        for r in d.sort_values("unit_cost", kind="stable").itertuples():
            if r.unit_cost >= PENALTY:
                break
            amt = min(supply[r.plant], capacity[r.warehouse], demand[r.zone])
            flow[r.Index] = amt
            supply[r.plant] -= amt
            capacity[r.warehouse] -= amt
            demand[r.zone] -= amt
    else:
        matrices = [
            (d[node].to_numpy() == s.index.to_numpy()[:, None]).astype(float)
            for node, s in zip(["plant", "warehouse", "zone"], limits)
        ]
        # Eliminate shortage variables: demand minus all shipments to each zone.
        solution = linprog(
            d.unit_cost - PENALTY,
            A_ub=np.vstack(matrices),
            b_ub=np.concatenate(limits),
            bounds=(0, None),
            method="highs",
        )
        if not solution.success:
            raise RuntimeError(solution.message)
        flow = solution.x
    return d.assign(units=flow, freight=flow * d.unit_cost)


def analyze(routes: pd.DataFrame, decision: str, setting: int) -> dict:
    network = routes.assign(demand=(routes.demand * setting / 100).round())
    normal = allocate(network)
    busiest = normal.groupby("warehouse").units.sum().idxmax()
    if decision == "Busiest offline":
        network.loc[network.warehouse == busiest, "capacity"] = 0
    elif decision == "All offline":
        network["capacity"] = 0
    plan = normal if decision == "Normal operations" else allocate(network)
    baseline = allocate(network, greedy=True)
    comparison = pd.DataFrame(
        [metrics(plan, PENALTY), metrics(baseline, PENALTY)], index=["Minimum cost", "Greedy"]
    )
    zone = plan.groupby("zone").agg(demand=("demand", "first"), shipped=("units", "sum"))
    zone["unmet"] = zone.demand - zone.shipped
    return dict(comparison=comparison, detail=plan, zone=zone, busiest=busiest)
