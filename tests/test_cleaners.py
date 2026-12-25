import pytest

from csvcleaner import cleaners as c


def test_collapse_spaces():
    assert c.collapse_spaces("  a   b \t c ") == "a b c"


@pytest.mark.parametrize("raw", ["", "N/A", " n/a ", "null", "-", "NONE"])
def test_normalize_empty_markers(raw):
    assert c.normalize_empty(raw) == ""


def test_normalize_empty_keeps_real_value():
    assert c.normalize_empty("Dhaka") == "Dhaka"


def test_title_case_name():
    assert c.title_case_name("  aBU   sayed ") == "Abu Sayed"


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("01712-345678", "8801712345678"),
        ("+880 1811 222333", "8801811222333"),
        ("8801712345678", "8801712345678"),
        ("00447911123456", "447911123456"),
        ("12345", ""),
        ("abc", ""),
    ],
)
def test_normalize_phone(raw, expected):
    assert c.normalize_phone(raw) == expected


@pytest.mark.parametrize(
    "raw,expected",
    [("ABU@Example.com", "abu@example.com"), (" a@b.co ", "a@b.co"), ("rahima@example", ""), ("no at sign", "")],
)
def test_normalize_email(raw, expected):
    assert c.normalize_email(raw) == expected


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("05/03/2025", "2025-03-05"),
        ("2025-03-07", "2025-03-07"),
        ("7 Mar 2025", "2025-03-07"),
        ("31.12.2024", "2024-12-31"),
        ("31/02/2025", ""),
        ("yesterday", ""),
    ],
)
def test_normalize_date(raw, expected):
    assert c.normalize_date(raw) == expected


@pytest.mark.parametrize(
    "raw,expected",
    [("Tk 1,250.50", "1250.5"), ("2,000", "2000"), ("300", "300"), ("-12.5", "-12.5"), ("abc", ""), ("-", "")],
)
def test_normalize_number(raw, expected):
    assert c.normalize_number(raw) == expected
