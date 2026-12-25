"""Apply rules to rows: clean values, drop rows missing required fields, remove duplicates."""
from dataclasses import dataclass, field
from typing import Dict, List

from .cleaners import CLEANERS, normalize_empty
from .rules import Rules, RulesError


@dataclass
class Result:
    rows: List[Dict[str, str]] = field(default_factory=list)
    changed_cells: int = 0
    dropped_missing: int = 0
    dropped_duplicates: int = 0
    total_in: int = 0


def clean_rows(rows: List[Dict[str, str]], rules: Rules) -> Result:
    """Clean rows according to rules and return a Result with counters."""
    result = Result(total_in=len(rows))
    if rows:
        header = set(rows[0].keys())
        for name in list(rules.columns) + rules.dedupe_on + rules.required:
            if name not in header:
                raise RulesError(f"column '{name}' from the rules is not in the CSV header")
    seen = set()
    for row in rows:
        new_row = {}
        for column, value in row.items():
            value = value or ""
            cleaned = normalize_empty(value)
            cleaner = rules.columns.get(column)
            if cleaner:
                cleaned = CLEANERS[cleaner](cleaned)
            else:
                cleaned = cleaned.strip()
            if cleaned != value:
                result.changed_cells += 1
            new_row[column] = cleaned
        if any(not new_row[c] for c in rules.required):
            result.dropped_missing += 1
            continue
        if rules.dedupe_on:
            key = tuple(new_row[c].lower() for c in rules.dedupe_on)
            if all(key) and key in seen:
                result.dropped_duplicates += 1
                continue
            seen.add(key)
        result.rows.append(new_row)
    return result
