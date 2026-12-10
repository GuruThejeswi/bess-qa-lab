"""Core calculations for battery (BESS) test data."""
import pandas as pd


def energy_kwh(p_kw: pd.Series) -> float:
    """Integrate power (kW) over time to energy (kWh)."""
    dt_h = p_kw.index.to_series().diff().dt.total_seconds().div(3600).fillna(0)
    return float((p_kw * dt_h).sum())