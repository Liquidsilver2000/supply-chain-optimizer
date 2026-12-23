import numpy as np
import pandas as pd
from src.model import allocate, analyze
from src.preprocessing import prepare
from data.generate_data import generate


def test_two_routes():
    routes = pd.DataFrame(
        [["P", "A", "Z", 10, 3, 8, 1, 1], ["P", "B", "Z", 10, 8, 8, 2, 3]],
        columns=generate().columns,
    )
    for greedy in (False, True):
        plan = allocate(prepare(routes), greedy)
        np.testing.assert_allclose(plan.units, [3, 5])
        assert plan.freight.sum() == 31


def test_conservation_and_shortage():
    d = prepare(generate())
    for setting in ["Normal operations", "Busiest offline", "All offline"]:
        r = analyze(d, setting, 100)
        p = r["detail"]
        assert p.units.min() >= 0
        for group, limit in [("warehouse", "capacity"), ("plant", "supply"), ("zone", "demand")]:
            assert (p.groupby(group).units.sum() <= p.groupby(group)[limit].first() + 1e-8).all()
        assert np.isclose(p.units.sum(), r["zone"].shipped.sum())
        assert r["comparison"].iloc[0, 1:].sum() <= r["comparison"].iloc[1, 1:].sum() + 1e-6
        if setting == "All offline":
            assert r["zone"].unmet.sum() == d.groupby("zone").demand.first().sum()
