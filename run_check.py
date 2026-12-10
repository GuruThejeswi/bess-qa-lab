"""Daily BESS round-trip check from two meter exports.

Usage: python run_check.py CHARGE_CSV DISCHARGE_CSV [LIMIT]
"""
import sys
from pathlib import Path

from bess.meter import load_meter_csv
from bess.analysis import round_trip_efficiency


def build_report(charge_csv, discharge_csv, limit=0.85):
    charge = load_meter_csv(charge_csv)
    discharge = load_meter_csv(discharge_csv)
    rte = round_trip_efficiency(charge, discharge)
    result = "PASS" if rte >= limit else "FAIL"
    lines = [
        "BESS round-trip check",
        f"Charged:     {charge.sum():10.1f} kWh",
        f"Discharged:  {discharge.sum():10.1f} kWh",
        f"RTE:         {rte:10.1%}   (limit {limit:.1%})",
        f"Result:      {result}",
    ]
    return "\n".join(lines), result


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    limit = float(argv[3]) if len(argv) > 3 else 0.85
    report, result = build_report(argv[1], argv[2], limit)
    print(report)
    out = Path("reports")
    out.mkdir(exist_ok=True)
    (out / "rte_report.txt").write_text(report + "\n", encoding="utf-8")
    print(f"\nSaved to {out / 'rte_report.txt'}")
    return 0 if result == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))