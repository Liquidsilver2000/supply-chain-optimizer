from math import isfinite
from pathlib import Path

import pandas as pd

import streamlit as st

from data.generate_data import generate
from src.preprocessing import prepare
from src.model import analyze
from src.visualization import charts
from src import presentation as project
from src.interface import export_view, filter_rows

ROOT = Path(__file__).resolve().parent
st.set_page_config(
    page_title=project.TITLE, page_icon="◆", layout="wide", initial_sidebar_state="collapsed"
)
st.markdown(
    """<style>
.stApp{background:radial-gradient(ellipse at 88% 0%,#13303f 0%,#080c16 49%)}
.block-container{max-width:82rem;padding-top:3.5rem}
div[data-testid="stMetric"]{background:linear-gradient(130deg,#142634ec,#101827e8);border:1px solid #315362;border-radius:14px;padding:1rem}
div[data-testid="stMetricLabel"]{color:#c7e0e5} h1{letter-spacing:-.035em}
:focus-visible{outline:3px solid #42dce8!important;outline-offset:3px}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:0s!important;transition:none!important}}
</style>""",
    unsafe_allow_html=True,
)


@st.cache_data(max_entries=6)
def dataset(seed: int, scale: float):
    return generate(seed, scale)


@st.cache_data(max_entries=6)
def prepared_sample(seed: int, scale: float):
    return prepare(dataset(seed, scale))


@st.cache_data(max_entries=12)
def scenario(seed: int, scale: float, decision, setting):
    return analyze(prepared_sample(seed, scale), decision, setting)


def reset():
    for key in ("seed", "scale", "decision", "setting", "selection", "stage", "extra"):
        st.session_state.pop(key, None)


st.markdown("""<style>
[data-testid="stMainBlockContainer"]{padding-top:3.75rem!important}
.simulation-label{display:inline-flex;align-items:center;width:fit-content;max-width:100%;color:#42DCE8;background:rgba(66,220,232,.08);border:1px solid rgba(66,220,232,.35);border-radius:999px;padding:7px 16px;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.25px;text-transform:uppercase;white-space:normal;overflow-wrap:anywhere;margin:0 0 20px}
h1{color:#F8FAFC!important;font-size:clamp(24px,4vw,44px)!important;font-weight:800!important;line-height:1.18!important;margin:0 0 8px!important}
</style>""",unsafe_allow_html=True)
st.markdown('<div class="simulation-label">SYNTHETIC DEMONSTRATION · EDUCATIONAL SIMULATION</div>',unsafe_allow_html=True)
st.title(project.TITLE)
st.write(project.QUESTION)
controls, study = st.columns([4, 1])
with controls.expander("Scenario controls"):
    left, right = st.columns(2)
    seed = left.number_input("Random seed", 0, 99999, 42, key="seed")
    scale = right.select_slider(
        "Dataset scale", options=[0.5, 1.0, 1.5, 2.0], value=1.0, key="scale"
    )
    decision = left.selectbox(project.DECISION, list(project.OPTIONS), key="decision")
    low, high, default, step = project.RANGE
    setting = right.slider(project.SETTING, low, high, default, step, key="setting")
    st.button("Reset default scenario", on_click=reset)
raw = dataset(seed, scale)
prepared = prepared_sample(seed, scale)
result = scenario(seed, scale, decision, setting)
guide = scenario(seed, scale, project.OPTIONS[1], setting)
normal = scenario(seed, scale, project.OPTIONS[0], setting)
scores = result["comparison"]
guide_table = pd.concat(
    [normal["comparison"], guide["comparison"]],
    keys=project.OPTIONS[:2],
    names=[project.DECISION, "Method"],
).reset_index()
summary = project.interpret(result)


@st.dialog("View Case Study", width="large")
def case_study():
    sections = [
        ("Executive summary", project.SUMMARY),
        ("Business problem", project.QUESTION),
        ("Dataset overview", project.DATA),
        ("Technical methodology", project.METHOD),
        ("Analytical results", summary),
        ("Business insights", project.INSIGHT),
        ("Guided experiment", project.ACTION),
        ("Limitations", project.LIMIT),
        ("Future enhancements", project.FUTURE),
    ]
    for title, content in sections:
        st.subheader(title)
        st.write(content)
    st.dataframe(guide_table)


if study.button("View Case Study", width="stretch"):
    case_study()
for column, (name, value) in zip(st.columns(3), scores.iloc[0].items()):
    difference = value - scores.iloc[1][name]
    delta = f"{difference:+,.{project.DIGITS}f} vs baseline" if isfinite(difference) else None
    column.metric(
        name,
        f"{value:,.{project.DIGITS}f}" if isfinite(value) else "Undefined",
        delta=delta,
        help=f"Whole scenario compared with {scores.index[1]}. A difference requires two defined values.",
        delta_color="off",
    )
stages = [
    "Executive overview",
    "Synthetic data",
    "Exploration",
    "Preparation",
    "Modeling",
    "Evaluation",
    "Simulation",
    "Business insights",
    "Methodology",
]
navigation, drilldown = st.columns(2)
stage = navigation.selectbox("Workflow", stages, key="stage")
details = result["detail"]
options = ["All"] + sorted(details[project.SELECT].dropna().astype(str).unique().tolist())
if st.session_state.get("selection") not in options:
    st.session_state["selection"] = "All"
selection = drilldown.selectbox(project.FILTER, options, key="selection")
view = filter_rows(details, project.SELECT, selection)
if stage in ("Executive overview", "Evaluation", "Simulation"):
    if stage == "Simulation":
        st.subheader("Guided comparison")
        st.write(project.ACTION)
        st.dataframe(guide_table)
        st.caption(
            f"Fixed seed {seed} and scale {scale:g}. Only {project.DECISION.lower()} changes in this comparison. {project.SETTING} = {setting}."
        )
    if stage == "Evaluation":
        st.write(project.METHOD)
        st.dataframe(scores)
    if view.empty:
        st.info("No matching observations for this selection.")
    else:
        charts(result, view, stage)
    st.subheader("Selected results")
    st.dataframe(view, hide_index=True)
elif stage == "Synthetic data":
    st.write(project.DATA)
    st.dataframe(raw.head(200), hide_index=True)
    st.caption(f"{len(raw):,} records · {raw.isna().sum().sum():,} missing cells")
elif stage == "Exploration":
    st.dataframe(raw.describe(include="all").T.astype(str))
    project.explore(raw)
elif stage == "Preparation":
    st.write(project.PREP)
    st.dataframe(project.preview(prepared).head(150), hide_index=True)
elif stage == "Modeling":
    st.write(project.METHOD)
    st.dataframe(scores)
    st.dataframe(view.head(150), hide_index=True)
elif stage == "Business insights":
    st.write(summary)
    st.write(project.INSIGHT)
    st.dataframe(guide_table)
else:
    st.markdown((ROOT / "docs/methodology.md").read_text(encoding="utf-8"))
    st.markdown((ROOT / "docs/data_dictionary.md").read_text(encoding="utf-8"))
settings = dict(seed=seed, scale=scale, decision=decision, setting=setting, selection=selection)
csv, config = export_view(view, settings)
left, right = st.columns(2)
left.download_button("Export selected results", csv, "results.csv", "text/csv", on_click="ignore")
right.download_button(
    "Export scenario settings", config, "settings.json", "application/json", on_click="ignore"
)
