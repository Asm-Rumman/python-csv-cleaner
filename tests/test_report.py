from csvcleaner.pipeline import Result
from csvcleaner.report import format_report


def test_report_contains_counts():
    result = Result(rows=[{"a": "1"}], changed_cells=3, dropped_missing=2, dropped_duplicates=1, total_in=4)
    text = format_report(result)
    assert "Rows read:            4" in text
    assert "Rows kept:            1" in text
    assert "Dropped (missing):    2" in text
    assert "Dropped (duplicates): 1" in text
    assert "Cells changed:        3" in text
