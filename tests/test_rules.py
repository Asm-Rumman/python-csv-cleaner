import json

import pytest

from csvcleaner.rules import RulesError, load_rules, parse_rules


def test_parse_valid_rules():
    rules = parse_rules({"columns": {"A": "name"}, "dedupe_on": ["A"], "required": ["A"]})
    assert rules.columns == {"A": "name"}
    assert rules.dedupe_on == ["A"]


def test_defaults_are_empty():
    rules = parse_rules({})
    assert rules.columns == {} and rules.dedupe_on == [] and rules.required == []


def test_unknown_cleaner_is_rejected():
    with pytest.raises(RulesError, match="unknown cleaner"):
        parse_rules({"columns": {"A": "magic"}})


def test_not_an_object():
    with pytest.raises(RulesError):
        parse_rules([1, 2])


def test_bad_list_type():
    with pytest.raises(RulesError, match="required"):
        parse_rules({"required": "Name"})


def test_load_rules_invalid_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(RulesError, match="not valid JSON"):
        load_rules(str(path))


def test_load_rules_ok(tmp_path):
    path = tmp_path / "ok.json"
    path.write_text(json.dumps({"columns": {"A": "text"}}), encoding="utf-8")
    assert load_rules(str(path)).columns == {"A": "text"}
