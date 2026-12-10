"""Core calculations for battery (BESS) test data."""
import pandas as pd


def energy_kwh(p_kw: pd.Series) -> float:
    """Integrate power (kW) over time to energy (kWh)."""
    dt_h = p_kw.index.to_series().diff().dt.total_seconds().div(3600).fillna(0)
    return float((p_kw * dt_h).sum())


def round_trip_efficiency(charge_kwh, discharge_kwh):
    """RTE = energy out / energy in.

    Takes kWh per interval (list or pandas Series) for charge and discharge.
    Note: on meter data this includes auxiliary load and assumes the
    state of charge is the same at start and end.
    """
    e_in = float(sum(charge_kwh))
    e_out = float(sum(discharge_kwh))
    if e_in <= 0:
        raise ValueError("No charged energy: RTE is undefined")
    return e_out / e_in