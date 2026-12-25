# python-csv-cleaner

A command-line tool that cleans messy CSV files (attendance lists, beneficiary registers, survey exports) using a small JSON rules file. Standard library only; tests use pytest.

## Problem it solves

Forms and spreadsheets filled by many people give the same data in many shapes: `01712-345678` and `+880 1712 345678` for one phone number, `05/03/2025` and `5 Mar 2025` for one date, `N/A` and `-` for "nothing", and the same person typed twice. This tool applies explicit, predictable rules to fix those, and tells you exactly how many rows and cells it changed.

## Features

- Six cleaners: `text`, `name`, `phone`, `email`, `date`, `number`
- Markers like `N/A`, `null`, `none`, `-` become empty in every column
- Drops rows with an empty required column
- Removes duplicates on one or more columns (first row wins)
- Handles UTF-8 files with a BOM (Excel exports)
- Clear errors for a missing file, bad JSON or a rules column that is not in the CSV
- Short report of rows read, kept, dropped and cells changed

## Tech stack

Python 3.9+, standard library (`csv`, `json`, `argparse`, `re`, `datetime`), pytest for tests.

## Project structure

```
python-csv-cleaner/
  csvcleaner/
    __init__.py     version
    __main__.py     enables python -m csvcleaner
    cleaners.py     pure value cleaning functions
    rules.py        rules file parsing and validation
    pipeline.py     applies rules to rows (clean, drop, dedupe)
    report.py       text summary
    cli.py          argument parsing and file handling
  tests/            test_cleaners, test_rules, test_pipeline, test_report, test_cli
  sample/           messy.csv and rules.json to try
  docs/rules.md     rules file reference
  pyproject.toml    package metadata
  requirements-dev.txt
```

## Setup

```
git clone https://github.com/Asm-Rumman/python-csv-cleaner.git
cd python-csv-cleaner
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Usage

```
python3 -m csvcleaner sample/messy.csv sample/rules.json -o clean.csv
```

Example rules file (`sample/rules.json`):

```
{
  "columns": {"Name": "name", "Phone": "phone", "Email": "email", "Joined": "date", "Amount": "number"},
  "dedupe_on": ["Phone"],
  "required": ["Name"]
}
```

On the sample file the report printed on screen reads:

```
Rows read:            6
Rows kept:            3
Dropped (missing):    1
Dropped (duplicates): 2
Cells changed:        18
```

and `clean.csv` contains three rows, for example `Abu Sayed,8801712345678,abu@example.com,2025-03-05,1250.5`. Without `-o` the cleaned CSV is printed to the screen and the report goes to standard error. Use `--quiet` to hide the report. Full rules reference: [docs/rules.md](docs/rules.md).

## Running the tests

```
python3 -m pytest
```

There are 50 tests covering every cleaner, rules validation, the pipeline and the command line (including a BOM file and error exit codes).

## Limitations and next steps

- Dates are read day-first (`05/03/2025` is 5 March); month-first data needs a different format list.
- Phone cleaning assumes the Bangladesh country code `880` for numbers starting with `0`; it does not validate real operator prefixes.
- Name cleaning is simple capitalisation and will not handle names like `McDonald` specially.
- Possible next steps: a `--country-code` option, a dry-run mode, fuzzy duplicate matching, and Excel input.

This is a learning project, written to practise clean structure and testing.
