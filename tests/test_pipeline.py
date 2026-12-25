import pytest

from csvcleaner.pipeline import clean_rows
from csvcleaner.rules import Rules, RulesError


def make_rows():
    return [
        {"Name": " abu  SAYED", "Phone": "01712-345678"},
        {"Name": "Abu Sayed", "Phone": "8801712345678"},
        {"Name": "", "Phone": "01999000111"},
        {"Name": "Karim", "Phone": "N/A"},
    ]


def test_clean_drops_missing_and_duplicates():
    rules = Rules(columns={"Name": "name", "Phone": "phone"}, dedupe_on=["Phone"], required=["Name"])
    result = clean_rows(make_rows(), rules)
    assert result.total_in == 4
    assert [r["Name"] for r in result.rows] == ["Abu Sayed", "Karim"]
    assert result.dropped_duplicates == 1
    assert result.dropped_missing == 1


def test_empty_dedupe_key_is_not_treated_as_duplicate():
    rows = [{"Name": "A", "Phone": ""}, {"Name": "B", "Phone": ""}]
    result = clean_rows(rows, Rules(dedupe_on=["Phone"]))
    assert len(result.rows) == 2


def test_changed_cells_counted():
    rows = [{"Name": "  bob "}]
    result = clean_rows(rows, Rules(columns={"Name": "name"}))
    assert result.changed_cells == 1
    assert result.rows == [{"Name": "Bob"}]


def test_unknown_column_raises():
    with pytest.raises(RulesError, match="not in the CSV header"):
        clean_rows([{"A": "1"}], Rules(columns={"B": "text"}))


def test_no_rows():
    result = clean_rows([], Rules(columns={"B": "text"}))
    assert result.rows == [] and result.total_in == 0


def test_none_values_become_empty():
    result = clean_rows([{"A": None}], Rules())
    assert result.rows == [{"A": ""}]
