# tests/test_issue.py: tests for src/mailroom/issue.py
#
# Run:  uv run pytest
#
# The broken example is issues/issue-01.md with three lines changed. A silent .replace
# would make the problem list shorter than expected, so the test would fail loudly.

import pytest

from mailroom.issue import check_issue, read_issue

ISSUE_01_PATH: str = "issues/issue-01.md"


def test_read_issue_gives_the_file_text() -> None:
    text: str = read_issue(ISSUE_01_PATH)
    assert text.startswith("Subject: The Steep Club opens Monday")


def test_good_issue_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_issue(issue) == []


def test_several_mistakes_give_every_problem_in_rule_order() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    issue = issue.replace(
        "Subject: The Steep Club opens Monday",
        "Subject: The Steep Club opens Monday for all tea lovers now!",
    )
    issue = issue.replace("Hi {{first_name}},", "Hi there,")
    issue = issue.replace("[Join The Steep Club](https://kettlebird.example/steep-club)", "")
    assert check_issue(issue) == [
        "subject is 51 characters, more than 50",
        "greeting does not use {{first_name}}",
        "main link is missing",
    ]


# --- errors commands.py relies on (it catches these and prints a friendly message) ---


def test_read_issue_missing_file_raises_file_not_found() -> None:
    with pytest.raises(FileNotFoundError):
        read_issue("issues/no-such-file.md")
