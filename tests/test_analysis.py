import pandas as pd
import pytest

from bess.analysis import energy_kwh, round_trip_efficiency, usable_capacity
def test_energy_one_hour_at_500kw(): 
    idx = pd.date_range("2026-12-01 00:00", periods=3601, freq="1s")
    p = pd.Series(500.0, index=idx)
    result = energy_kwh(p)
    assert result == pytest.approx(500.0)

def test_rte_is_ninety_percent():
    charge = [250.0, 250.0]      # 500 kWh in
    discharge = [225.0, 225.0]   # 450 kWh out
    assert round_trip_efficiency(charge, discharge) == pytest.approx(0.90)


def test_rte_without_charge_is_rejected():
    with pytest.raises(ValueError):
        round_trip_efficiency([0.0, 0.0], [100.0])

def test_usable_capacity_is_largest_discharge_block():
    discharge = [0.0, 100.0, 100.0, 0.0, 0.0, 50.0, 0.0]   # blocks: 200 and 50
    assert usable_capacity(discharge) == pytest.approx(200.0)


def test_usable_capacity_without_discharge_is_zero():
    assert usable_capacity([0.0, 0.0, 0.0]) == 0.0