# tests/test_subscribers.py: tests for src/mailroom/subscribers.py
#
# Run:  uv run pytest

from datetime import date

from mailroom.subscribers import (
    SUBSCRIBERS_FILE,
    count_emails,
    count_group,
    count_joined_between,
    first_monday_of_next_month,
    parse_year_month_day,
    read_subscribers,
    subscriber_emails,
    subscriber_records,
)

EXPECTED_HEADER: str = "first_name,last_name,email,group,joined_on,consent"


def test_read_gives_text() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert isinstance(text, str), "reading the file should give back text (str)"


def test_first_line_is_the_header() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    lines: list[str] = text.splitlines()
    assert len(lines) > 0, "the file should not be empty"
    assert lines[0] == EXPECTED_HEADER, "the first line should be the header"


def test_total_emails_is_24() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_emails(text) == 24, "there should be 24 emails"


def test_daily_drinkers_has_8_rows() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_group(text, "daily-drinkers") == 8, "daily-drinkers should have 8 rows"


# --- first_monday_of_next_month --------------------------------------------


def test_first_monday_after_mid_november() -> None:
    assert first_monday_of_next_month(date(2026, 11, 20)) == date(2026, 12, 7)


def test_first_monday_when_run_date_is_itself_a_monday() -> None:
    assert first_monday_of_next_month(date(2026, 12, 7)) == date(2027, 1, 4)


def test_first_monday_crosses_into_the_next_year() -> None:
    assert first_monday_of_next_month(date(2026, 12, 31)) == date(2027, 1, 4)


def test_first_monday_when_the_1st_is_a_monday() -> None:
    assert first_monday_of_next_month(date(2026, 5, 15)) == date(2026, 6, 1)


def test_first_monday_from_the_end_of_february() -> None:
    assert first_monday_of_next_month(date(2026, 2, 28)) == date(2026, 3, 2)


# --- count_joined_between (both start and end dates count) ------------------


def test_joined_between_both_ends_included() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 10, 21), date(2026, 11, 20)) == 7


def test_joined_between_start_one_day_later_drops_a_row() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 10, 22), date(2026, 11, 20)) == 6


def test_joined_between_end_two_days_earlier_drops_a_row() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 10, 21), date(2026, 11, 18)) == 6


def test_joined_between_single_day() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 10, 21), date(2026, 10, 21)) == 1


def test_joined_between_month_with_no_joiners() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 12, 1), date(2026, 12, 31)) == 0


def test_joined_between_whole_year_counts_everyone() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert count_joined_between(text, date(2026, 1, 1), date(2026, 12, 31)) == 24


# --- parse_year_month_day (YYYY-MM-DD, as typed after next-monday) ----------


def test_parse_last_day_of_the_year() -> None:
    assert parse_year_month_day("2026-12-31") == date(2026, 12, 31)


def test_parse_end_of_february() -> None:
    assert parse_year_month_day("2026-02-28") == date(2026, 2, 28)


def test_parse_leading_zeros() -> None:
    assert parse_year_month_day("2026-05-01") == date(2026, 5, 1)


def test_parse_next_year() -> None:
    assert parse_year_month_day("2027-01-04") == date(2027, 1, 4)


# --- subscriber_emails ------------------------------------------------------


def test_subscriber_emails_has_24_addresses() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert len(subscriber_emails(text)) == 24


def test_subscriber_emails_first_address() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert subscriber_emails(text)[0] == "ayesha.khan@example.com"


def test_subscriber_emails_last_address() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert subscriber_emails(text)[23] == "jonas.berg@example.com"


def test_subscriber_emails_skips_the_header() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert "email" not in subscriber_emails(text)


# --- subscriber_records -----------------------------------------------------


def test_subscriber_records_has_24_records() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert len(subscriber_records(text)) == 24


def test_subscriber_records_first_record() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert subscriber_records(text)[0] == {"first_name": "Ayesha", "email": "ayesha.khan@example.com"}


def test_subscriber_records_last_record() -> None:
    text: str = read_subscribers(SUBSCRIBERS_FILE)
    assert subscriber_records(text)[23] == {"first_name": "Jonas", "email": "jonas.berg@example.com"}
