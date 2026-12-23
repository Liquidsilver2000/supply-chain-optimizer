import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


def charts(result: dict, view, stage: str):
    steps = []
    for source, target in [("plant", "warehouse"), ("warehouse", "zone")]:
        edges = view.groupby([source, target]).units.sum().reset_index()
        steps.extend((a, b, v) for a, b, v in edges.itertuples(index=False, name=None) if v > 0)
    nodes = sorted(set(view.plant) | set(view.warehouse) | set(view.zone))
    if steps:
        st.plotly_chart(
            go.Figure(
                go.Sankey(
                    node=dict(label=nodes, color="#42dce8"),
                    link=dict(
                        source=[nodes.index(a) for a, _, _ in steps],
                        target=[nodes.index(b) for _, b, _ in steps],
                        value=[v for _, _, v in steps],
                    ),
                )
            ).update_layout(title="Shipment flows · units", height=370)
        )
    else:
        st.info("This selection carries no freight.")
    used = view.groupby("warehouse").agg(
        shipped=("units", "sum"), capacity=("capacity", "first"), freight=("freight", "sum")
    )
    st.plotly_chart(
        px.bar(
            used.reset_index(),
            x="warehouse",
            y=["shipped", "capacity"],
            barmode="group",
            title="Throughput and available capacity · units",
            hover_data=["freight"],
        )
    )
    st.dataframe(used)
    st.caption("Network-wide service by zone, with units routed through the selected warehouses")
    st.dataframe(result["zone"].assign(selected_flow=view.groupby("zone").units.sum()))
