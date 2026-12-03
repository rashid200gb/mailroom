# tests/test_mailer.py: tests for src/mailroom/mailer.py
#
# Run:  uv run pytest
#
# No test here imports smtplib or connects to a mail server: build_message only
# builds a message in memory. Sending is checked by a real run against the pretend server.

from email.message import EmailMessage

from mailroom.issue import read_issue
from mailroom.mailer import SMTP_HOST, SMTP_PORT, build_message, fill_first_name

ISSUE_01_PATH: str = "issues/issue-01.md"
TO_ADDRESS: str = "ayesha.khan@example.com"
FROM_ADDRESS: str = "newsletter@example.com"


def build_issue_01_message() -> EmailMessage:
    return build_message(read_issue(ISSUE_01_PATH), TO_ADDRESS, FROM_ADDRESS)


def test_message_is_to_the_given_address() -> None:
    assert build_issue_01_message()["To"] == "ayesha.khan@example.com"


def test_message_is_from_the_given_address() -> None:
    assert build_issue_01_message()["From"] == "newsletter@example.com"


def test_subject_is_the_text_after_the_label() -> None:
    assert build_issue_01_message()["Subject"] == "The Steep Club opens Monday"


def test_body_starts_at_the_greeting() -> None:
    body: str = build_issue_01_message().get_content()
    assert body.startswith("Hi {{first_name}},\n")


def test_body_ends_with_the_footer() -> None:
    body: str = build_issue_01_message().get_content()
    assert body.endswith("Unsubscribe: {{unsubscribe_url}}\n")


def test_body_has_13_lines() -> None:
    body: str = build_issue_01_message().get_content()
    assert len(body.splitlines()) == 13


def test_body_has_no_subject_or_preview_line() -> None:
    body: str = build_issue_01_message().get_content()
    assert "Subject:" not in body
    assert "Preview:" not in body


def test_only_the_pretend_local_server_is_used() -> None:
    assert SMTP_HOST == "localhost"
    assert SMTP_PORT == 8025


# --- fill_first_name --------------------------------------------------------


def test_fill_first_name_greets_by_name() -> None:
    filled: str = fill_first_name(read_issue(ISSUE_01_PATH), "Ayesha")
    assert "Hi Ayesha," in filled


def test_fill_first_name_removes_the_placeholder() -> None:
    filled: str = fill_first_name(read_issue(ISSUE_01_PATH), "Ayesha")
    assert "{{first_name}}" not in filled


def test_fill_first_name_leaves_other_placeholders() -> None:
    filled: str = fill_first_name(read_issue(ISSUE_01_PATH), "Ayesha")
    assert "{{unsubscribe_url}}" in filled
    assert "{{company_address}}" in filled


def test_fill_first_name_leaves_the_original_unchanged() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    fill_first_name(issue, "Ayesha")
    assert "{{first_name}}" in issue
