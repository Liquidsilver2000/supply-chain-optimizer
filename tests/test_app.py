import json
from io import StringIO
from pathlib import Path
import pandas as pd
from streamlit.testing.v1 import AppTest
from src.interface import export_view, filter_rows
from src import presentation as project


def test_reset_stages_and_scenario():
    app = AppTest.from_file(
        str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=90
    ).run()
    assert not app.exception
    initial = [m.value for m in app.metric]
    app.number_input(key="seed").set_value(12)
    app.selectbox(key="decision").select(project.OPTIONS[1]).run()
    assert not app.exception
    app.selectbox(key="selection").select_index(1).run()
    assert not app.exception
    for stage in app.selectbox(key="stage").options:
        app.selectbox(key="stage").select(stage).run()
        assert not app.exception
    next(b for b in app.button if b.label == "Reset default scenario").click().run()
    assert app.number_input(key="seed").value == 42
    assert app.selectbox(key="decision").value == project.OPTIONS[0]
    assert app.selectbox(key="stage").value == "Executive overview"
    assert app.selectbox(key="selection").value == "All"
    assert initial == [m.value for m in app.metric]


def test_filtered_exports_and_empty():
    df = pd.DataFrame({"group": ["a", "b", "a"], "value": [4, 6, 7]})
    assert filter_rows(df, "group", "none").empty
    settings = {"selection": "a", "seed": 42}
    view = filter_rows(df, "group", settings["selection"])
    csv, encoded = export_view(view, settings)
    pd.testing.assert_frame_equal(pd.read_csv(StringIO(csv)), view.reset_index(drop=True))
    assert json.loads(encoded) == settings
