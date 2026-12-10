import pandas as pd
import pytest

from bess.analysis import energy_kwh
def test_energy_one_hour_at_500kw(): 
    idx = pd.date_range("2026-12-01 00:00", periods=3601, freq="1s")
    p = pd.Series(500.0, index=idx)
    result = energy_kwh(p)
    assert result == pytest.approx(500.0)