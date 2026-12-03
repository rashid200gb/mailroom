# subscribers.py: read the subscribers file and count its rows
#
# tests/test_subscribers.py tests these functions. Run the tests with:  uv run pytest

from datetime import date, timedelta

SUBSCRIBERS_FILE: str = "data/subscribers.csv"
HEADER_LINES: int = 1   # the first line holds column names, not a subscriber
FIRST_NAME_COLUMN: int = 0
EMAIL_COLUMN: int = 2   # first_name=0, last_name=1, email=2
GROUP_COLUMN: int = 3   # first_name=0, last_name=1, email=2, group=3
JOINED_COLUMN: int = 4  # joined_on, written as DD/MM/YYYY
MONDAY: int = 0         # .weekday() counts Monday as 0
DECEMBER: int = 12


def read_subscribers(path: str) -> str:
    """Promise: give back the whole file at `path` as one piece of text."""
    with open(path, encoding="utf-8") as file:
        return file.read()


def count_emails(text: str) -> int:
    """Promise: count the subscriber rows (one email per row, header not counted)."""
    lines: list[str] = text.splitlines()
    return len(lines) - HEADER_LINES


def count_group(text: str, group: str) -> int:
    """Promise: count the rows whose group column equals `group`."""
    count: int = 0
    for line in text.splitlines():
        fields: list[str] = line.split(",")
        if fields[GROUP_COLUMN] == group:
            count += 1
    return count


def first_day_of_next_month(run_date: date) -> date:
    """Promise: give back the 1st of the month after `run_date`'s month."""
    if run_date.month == DECEMBER:
        return date(run_date.year + 1, 1, 1)
    return date(run_date.year, run_date.month + 1, 1)


def first_monday_of_next_month(run_date: date) -> date:
    """Promise: give back the first Monday of the month after `run_date`'s month."""
    day: date = first_day_of_next_month(run_date)
    while day.weekday() != MONDAY:
        day = day + timedelta(days=1)
    return day


def parse_day_month_year(text: str) -> date:
    """Promise: turn text like "14/09/2026" (DD/MM/YYYY) into a date."""
    parts: list[str] = text.split("/")
    return date(int(parts[2]), int(parts[1]), int(parts[0]))


def is_in_range(day: date, start: date, end: date) -> bool:
    """Rule: a day exactly on `start` or `end` counts (both ends included)."""
    return start <= day and day <= end


def count_joined_between(text: str, start: date, end: date) -> int:
    """Promise: count the rows whose joined_on date is from `start` to `end`, both included."""
    lines: list[str] = text.splitlines()
    count: int = 0
    for index in range(HEADER_LINES, len(lines)):
        fields: list[str] = lines[index].split(",")
        joined_on: date = parse_day_month_year(fields[JOINED_COLUMN])
        if is_in_range(joined_on, start, end):
            count += 1
    return count


def parse_year_month_day(text: str) -> date:
    """Promise: turn text like "2026-12-31" (YYYY-MM-DD) into a date."""
    parts: list[str] = text.split("-")
    return date(int(parts[0]), int(parts[1]), int(parts[2]))


def subscriber_emails(text: str) -> list[str]:
    """Promise: give back every subscriber's email address, in file order (header skipped)."""
    lines: list[str] = text.splitlines()
    emails: list[str] = []
    for index in range(HEADER_LINES, len(lines)):
        fields: list[str] = lines[index].split(",")
        emails.append(fields[EMAIL_COLUMN])
    return emails


def subscriber_records(text: str) -> list[dict[str, str]]:
    """Promise: give back one record per subscriber, {"first_name": ..., "email": ...}, in file order."""
    lines: list[str] = text.splitlines()
    records: list[dict[str, str]] = []
    for index in range(HEADER_LINES, len(lines)):
        fields: list[str] = lines[index].split(",")
        records.append({"first_name": fields[FIRST_NAME_COLUMN], "email": fields[EMAIL_COLUMN]})
    return records
