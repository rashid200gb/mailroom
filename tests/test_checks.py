# tests/test_checks.py: tests for src/mailroom/checks.py
#
# Run:  uv run pytest
#
# The broken examples are issues/issue-01.md with only its first line changed.

from mailroom.checks import check_subject

ISSUE_01_PATH: str = "issues/issue-01.md"
ISSUE_01_SUBJECT_LINE: str = "Subject: The Steep Club opens Monday"


def read_issue(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        return file.read()


def test_good_issue_subject_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_subject(issue) == []


def test_subject_of_exactly_50_characters_is_allowed() -> None:
    subject_line_50: str = "Subject: The Steep Club opens Monday for all tea lovers now"
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_SUBJECT_LINE, subject_line_50)
    # setup check: the swap really happened, so this test is not just re-testing issue-01
    assert issue.splitlines()[0] == subject_line_50, "the 50-character subject should be the first line"
    assert check_subject(issue) == []


def test_subject_of_51_characters_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        ISSUE_01_SUBJECT_LINE,
        "Subject: The Steep Club opens Monday for all tea lovers now!",
    )
    assert check_subject(issue) == ["is 51 characters, more than 50"]


def test_first_line_not_a_subject_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        ISSUE_01_SUBJECT_LINE,
        "Title: The Steep Club opens Monday",
    )
    assert check_subject(issue) == ["line is missing"]
