import pandas as pd
import pytest
from bess.meter import load_meter_csv, find_gaps


def test_counter_becomes_kwh_per_interval(tmp_path):
    f = tmp_path / "charge.csv"
    f.write_text(
        "Nummer,Zeit,Energy [Wh]\n"
        "1,29.07.26 00:15:00,1000000\n"
        "2,29.07.26 00:30:00,1125000\n"
        "3,29.07.26 00:45:00,1250000\n"
    )
    kwh = load_meter_csv(f)
    assert list(kwh) == [125.0, 125.0]


def test_counter_going_backwards_is_rejected(tmp_path):
    f = tmp_path / "bad.csv"
    f.write_text(
        "Nummer,Zeit,Energy [Wh]\n"
        "1,29.07.26 00:15:00,1000000\n"
        "2,29.07.26 00:30:00,900000\n"
    )
    with pytest.raises(ValueError):
        load_meter_csv(f)

def test_find_gaps_counts_one_missing_reading():
    ts = pd.date_range("2026-07-29 00:15", periods=96, freq="15min")
    ts = ts.delete(50)                    # one reading lost
    assert find_gaps(ts) == 1


def test_find_gaps_complete_day_has_none():
    ts = pd.date_range("2026-07-29 00:15", periods=96, freq="15min")
    assert find_gaps(ts) == 0