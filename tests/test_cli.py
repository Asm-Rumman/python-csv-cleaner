import csv
import shutil
from pathlib import Path

from csvcleaner.cli import main

SAMPLE = Path(__file__).resolve().parent.parent / "sample"


def test_cli_end_to_end(tmp_path, capsys):
    out = tmp_path / "clean.csv"
    code = main([str(SAMPLE / "messy.csv"), str(SAMPLE / "rules.json"), "-o", str(out)])
    assert code == 0
    with open(out, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [r["Name"] for r in rows] == ["Abu Sayed", "Rahima Khatun", "Karim Uddin"]
    assert rows[0]["Phone"] == "8801712345678"
    assert rows[0]["Amount"] == "1250.5"
    assert rows[0]["Joined"] == "2025-03-05"
    assert rows[1]["Email"] == ""  # 'rahima@example' is not valid
    assert "Rows read:            6" in capsys.readouterr().err


def test_cli_prints_to_screen_and_quiet(capsys):
    code = main([str(SAMPLE / "messy.csv"), str(SAMPLE / "rules.json"), "--quiet"])
    captured = capsys.readouterr()
    assert code == 0
    assert captured.out.startswith("Name,Phone,Email,Joined,Amount")
    assert captured.err == ""


def test_cli_missing_input(capsys):
    code = main(["nope.csv", str(SAMPLE / "rules.json")])
    assert code == 2
    assert "error:" in capsys.readouterr().err


def test_cli_bad_rules_column(tmp_path, capsys):
    rules = tmp_path / "r.json"
    rules.write_text('{"columns": {"Missing": "text"}}', encoding="utf-8")
    code = main([str(SAMPLE / "messy.csv"), str(rules)])
    assert code == 2
    assert "not in the CSV header" in capsys.readouterr().err


def test_cli_handles_bom(tmp_path):
    src = tmp_path / "bom.csv"
    src.write_bytes("\ufeffName\n bob \n".encode("utf-8"))
    rules = tmp_path / "r.json"
    rules.write_text('{"columns": {"Name": "name"}}', encoding="utf-8")
    out = tmp_path / "o.csv"
    assert main([str(src), str(rules), "-o", str(out), "--quiet"]) == 0
    assert out.read_text(encoding="utf-8").splitlines() == ["Name", "Bob"]
