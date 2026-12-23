# Supply Chain Optimizer

How much freight and unfilled demand does a warehouse outage create? Compare normal operations with the busiest warehouse offline in Simulation.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Route production through distribution centers to meet zonal demand at minimum freight and shortage cost. Closing a busy warehouse can lower freight simply because fewer units ship. Read freight alongside fill and shortage penalties.

## Data and analytical workflow

Three plants and five warehouses serve eight zones at default scale. Seeded integer draws set leg rates, plant supply, warehouse throughput and zonal demand. A complete route has both legs. There are no missing routes.

Combine inbound and outbound rates for each path. Repeated node capacities and demand apply once per node. HiGHS solves a continuous linear program. Each path consumes equal units on both legs. Supply, warehouse capacity and zonal demand are upper bounds. Every unserved unit costs $60. Greedy takes the lowest-cost available path under identical limits.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8515
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8515
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. SciPy HiGHS solves the transportation LP. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

One-period demand is known. Fixed costs, truck sizes, inventory carryover and lead times are outside the model. Add multiple periods and a service commitment per zone.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default demand forecast (% of generated units).

```text
120 generated rows
Normal operations
The optimized plan fills 100.0% of demand for $8,591 in freight and $0 in shortage penalties. W1 handles the most units before the outage.
              Fill (%)  Freight ($)  Shortage penalty ($)
Minimum cost     100.0       8591.0                   0.0
Greedy           100.0       9051.0                   0.0
Busiest offline
The optimized plan fills 92.1% of demand for $8,266 in freight and $3,600 in shortage penalties. W1 handles the most units before the outage.
              Fill (%)  Freight ($)  Shortage penalty ($)
Minimum cost   92.0844       8266.0                3600.0
Greedy         92.0844       9128.0                3600.0
```

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)

[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
