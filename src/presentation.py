import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Supply Chain Optimizer"
SERIES = "Logistics"
QUESTION = "How much freight and unfilled demand does a warehouse outage create?"
ACTION = "Compare normal operations with the busiest warehouse offline in Simulation."
SUMMARY = "Route production through distribution centers to meet zonal demand at minimum freight and shortage cost."
DATA = "Three plants and five warehouses serve eight zones at default scale. Seeded integer draws set leg rates, plant supply, warehouse throughput and zonal demand. A complete route has both legs. There are no missing routes."
PREP = "Combine inbound and outbound rates for each path. Repeated node capacities and demand apply once per node."
METHOD = "HiGHS solves a continuous linear program. Each path consumes equal units on both legs. Supply, warehouse capacity and zonal demand are upper bounds. Every unserved unit costs $60. Greedy takes the lowest-cost available path under identical limits."
INSIGHT = "Closing a busy warehouse can lower freight simply because fewer units ship. Read freight alongside fill and shortage penalties."
LIMIT = "One-period demand is known. Fixed costs, truck sizes, inventory carryover and lead times are outside the model."
FUTURE = "Add multiple periods and a service commitment per zone."
DECISION = "Warehouse availability"
OPTIONS = ["Normal operations", "Busiest offline", "All offline"]
SETTING = "Demand forecast (% of generated units)"
RANGE = [50, 160, 100, 5]
SELECT = "warehouse"
FILTER = "Warehouse detail"
DIGITS = 1


def preview(prepared):
    return prepared


def explore(raw: pd.DataFrame):
    st.plotly_chart(
        px.histogram(raw.drop_duplicates("zone"), x="demand", title="Demand across zones · units")
    )


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"The optimized plan fills {scores.iloc[0, 0]:.1f}% of demand for ${scores.iloc[0, 1]:,.0f} in freight and ${scores.iloc[0, 2]:,.0f} in shortage penalties. {result['busiest']} handles the most units before the outage."
