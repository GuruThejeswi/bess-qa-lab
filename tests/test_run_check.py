from run_check import build_report


def write_counter(path, readings_wh):
    rows = ["Nummer,Zeit,Energy [Wh]"]
    for i, wh in enumerate(readings_wh, start=1):
        rows.append(f"{i},29.07.26 00:{15 * i:02d}:00,{wh}")
    path.write_text("\n".join(rows) + "\n")


def test_report_passes_at_ninety_percent(tmp_path):
    write_counter(tmp_path / "c.csv", [0, 250000, 500000])   # 500 kWh in
    write_counter(tmp_path / "d.csv", [0, 225000, 450000])   # 450 kWh out
    report, result = build_report(tmp_path / "c.csv", tmp_path / "d.csv")
    assert result == "PASS"
    assert "90.0%" in report


def test_report_fails_below_limit(tmp_path):
    write_counter(tmp_path / "c.csv", [0, 250000, 500000])
    write_counter(tmp_path / "d.csv", [0, 225000, 450000])
    _, result = build_report(tmp_path / "c.csv", tmp_path / "d.csv", limit=0.95)
    assert result == "FAIL"