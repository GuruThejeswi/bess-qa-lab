import pandas as pd
def load_meter_csv(path):
    """Read a 15-min meter export with a cumulative counter in Wh.

    Columns: Nummer, Zeit (dd.mm.yy HH:MM:SS), counter [Wh], ...
    Returns energy per interval in kWh, indexed by interval end time.
    """
    df = pd.read_csv(path)
    ts = pd.to_datetime(df["Zeit"], format="%d.%m.%y %H:%M:%S")
    counter_wh = pd.Series(df.iloc[:, 2].to_numpy(dtype=float), index=ts)
    kwh = counter_wh.diff().dropna() / 1000
    if (kwh < 0).any():
        raise ValueError("Counter went backwards: check for meter reset")
    return kwh

def find_gaps(timestamps, expected="15min"):
    """Count missing readings: steps longer than the expected interval."""
    steps = pd.Series(timestamps).diff().dropna()
    return int((steps >= pd.Timedelta(expected)).sum())