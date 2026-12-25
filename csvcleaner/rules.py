"""Rules file parsing.

A rules file is JSON like:
    {"columns": {"Name": "name", "Phone": "phone"}, "dedupe_on": ["Phone"],
     "required": ["Name"]}
"""
import json
from dataclasses import dataclass, field
from typing import Dict, List

from .cleaners import CLEANERS


class RulesError(ValueError):
    """Raised when a rules file is invalid."""


@dataclass
class Rules:
    columns: Dict[str, str] = field(default_factory=dict)
    dedupe_on: List[str] = field(default_factory=list)
    required: List[str] = field(default_factory=list)


def parse_rules(data: dict) -> Rules:
    if not isinstance(data, dict):
        raise RulesError("rules must be a JSON object")
    columns = data.get("columns", {})
    if not isinstance(columns, dict):
        raise RulesError("'columns' must be an object mapping column -> cleaner")
    for column, cleaner in columns.items():
        if cleaner not in CLEANERS:
            known = ", ".join(sorted(CLEANERS))
            raise RulesError(f"unknown cleaner '{cleaner}' for column '{column}' (known: {known})")
    for key in ("dedupe_on", "required"):
        value = data.get(key, [])
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise RulesError(f"'{key}' must be a list of column names")
    return Rules(columns=columns, dedupe_on=data.get("dedupe_on", []), required=data.get("required", []))


def load_rules(path: str) -> Rules:
    try:
        with open(path, encoding="utf-8") as handle:
            return parse_rules(json.load(handle))
    except json.JSONDecodeError as exc:
        raise RulesError(f"rules file is not valid JSON: {exc}") from exc
