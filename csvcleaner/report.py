"""Human-readable summary of a cleaning run."""
from .pipeline import Result


def format_report(result: Result) -> str:
    kept = len(result.rows)
    lines = [
        "CSV cleaning report",
        "-------------------",
        f"Rows read:            {result.total_in}",
        f"Rows kept:            {kept}",
        f"Dropped (missing):    {result.dropped_missing}",
        f"Dropped (duplicates): {result.dropped_duplicates}",
        f"Cells changed:        {result.changed_cells}",
    ]
    return "\n".join(lines)
