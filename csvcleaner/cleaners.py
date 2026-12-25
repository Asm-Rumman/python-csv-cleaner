"""Pure functions that clean a single value or a whole row.

Every function takes plain strings and returns plain strings, so they are
easy to test and to reuse outside the command line.
"""
import re
from datetime import datetime

# Date formats we try, in order. Day-first formats come before month-first ones
# because the data this tool was designed for comes from Bangladesh/UK style forms.
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%d %b %Y", "%d %B %Y"]

EMPTY_MARKERS = {"", "n/a", "na", "null", "none", "-", "--"}


def collapse_spaces(value: str) -> str:
    """Trim the value and replace runs of whitespace with one space."""
    return re.sub(r"\s+", " ", value).strip()


def normalize_empty(value: str) -> str:
    """Turn markers such as 'N/A' or '-' into an empty string."""
    return "" if collapse_spaces(value).lower() in EMPTY_MARKERS else value


def title_case_name(value: str) -> str:
    """Capitalise names: 'aBU sayed' -> 'Abu Sayed'; keeps 'McDonald'-like input simple."""
    value = collapse_spaces(value)
    return " ".join(part[:1].upper() + part[1:].lower() for part in value.split(" "))


def normalize_phone(value: str, country_code: str = "880") -> str:
    """Return digits only with the country code, or '' if it cannot be a phone number.

    '01712-345678' -> '8801712345678'. Numbers of 10-15 digits are accepted.
    """
    digits = re.sub(r"\D", "", value)
    if not digits:
        return ""
    if digits.startswith("00"):
        digits = digits[2:]
    elif digits.startswith("0"):
        digits = country_code + digits[1:]
    return digits if 10 <= len(digits) <= 15 else ""


def normalize_email(value: str) -> str:
    """Lower-case and trim an email; return '' when it does not look valid."""
    value = collapse_spaces(value).lower()
    return value if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value) else ""


def normalize_date(value: str) -> str:
    """Return an ISO date (YYYY-MM-DD) or '' if no known format matches."""
    value = collapse_spaces(value)
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def normalize_number(value: str) -> str:
    """Remove thousands separators and currency text: 'Tk 1,250.50' -> '1250.5'."""
    cleaned = re.sub(r"[^\d.\-]", "", value)
    if cleaned in ("", "-", ".", "-."):
        return ""
    try:
        number = float(cleaned)
    except ValueError:
        return ""
    return str(int(number)) if number == int(number) else str(number)


CLEANERS = {
    "text": collapse_spaces,
    "name": title_case_name,
    "phone": normalize_phone,
    "email": normalize_email,
    "date": normalize_date,
    "number": normalize_number,
}
