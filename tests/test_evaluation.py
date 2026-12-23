import numpy as np
from data.generate_data import generate
from src.preprocessing import prepare
from src.model import analyze


def test_independent_objective():
    r = analyze(prepare(generate()), "Busiest offline", 100)
    p = r["detail"]
    assert np.isclose(
        sum(row.units * (row.inbound_rate + row.outbound_rate) for row in p.itertuples()),
        r["comparison"].iloc[0, 1],
    )
    assert np.isclose(r["zone"].unmet.sum() * 60, r["comparison"].iloc[0, 2])
