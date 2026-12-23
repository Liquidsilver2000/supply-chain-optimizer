import pandas as pd
from data.generate_data import generate
from src.preprocessing import prepare
from src.presentation import preview


def test_generator_and_preparation():
    original = generate(42, 1.0)
    pd.testing.assert_frame_equal(original, generate(42, 1.0))
    assert not original.equals(generate(43, 1.0))
    assert original.columns.is_unique and len(original) > 0
    assert not preview(prepare(original)).empty
    assert not generate(42, 0.5).equals(generate(42, 2.0))
