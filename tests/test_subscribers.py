# tests/test_subscribers.py: tests for src/mailroom/subscribers.py
#
# Run:  uv run pytest

from mailroom.subscribers import SUBSCRIBERS_FILE, count_emails, count_group, read_subscribers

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
