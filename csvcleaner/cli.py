"""Command line entry point: python -m csvcleaner input.csv rules.json -o clean.csv"""
import argparse
import csv
import sys

from .pipeline import clean_rows
from .report import format_report
from .rules import RulesError, load_rules


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="csvcleaner", description="Clean a messy CSV file using a JSON rules file.")
    parser.add_argument("input", help="path to the CSV file to clean")
    parser.add_argument("rules", help="path to the JSON rules file")
    parser.add_argument("-o", "--output", help="where to write the cleaned CSV (default: print to screen)")
    parser.add_argument("--quiet", action="store_true", help="do not print the report")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        rules = load_rules(args.rules)
        with open(args.input, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
            fieldnames = reader.fieldnames or []
        result = clean_rows(rows, rules)
    except (OSError, RulesError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    out = open(args.output, "w", newline="", encoding="utf-8") if args.output else sys.stdout
    try:
        writer = csv.DictWriter(out, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(result.rows)
    finally:
        if args.output:
            out.close()
    if not args.quiet:
        print(format_report(result), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
