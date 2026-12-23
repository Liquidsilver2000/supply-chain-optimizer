import numpy as np
import pandas as pd


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    zones = max(2, round(8 * scale))
    demand = rng.integers(65, 125, zones)
    supply = rng.integers(240, 290, 3) * scale
    capacity = rng.integers(145, 185, 5) * scale
    inbound = rng.integers(2, 12, (3, 5))
    outbound = rng.integers(3, 18, (5, zones))
    return pd.DataFrame(
        [
            (
                f"P{p + 1}",
                f"W{w + 1}",
                f"Z{z + 1:02}",
                supply[p],
                capacity[w],
                demand[z],
                inbound[p, w],
                outbound[w, z],
            )
            for p, w, z in np.ndindex(3, 5, zones)
        ],
        columns=[
            "plant",
            "warehouse",
            "zone",
            "supply",
            "capacity",
            "demand",
            "inbound_rate",
            "outbound_rate",
        ],
    )
