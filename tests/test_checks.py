# tests/test_checks.py: tests for src/mailroom/checks.py
#
# Run:  uv run pytest
#
# The broken examples are issues/issue-01.md with only one line changed.

from mailroom.checks import check_preview, check_subject

ISSUE_01_PATH: str = "issues/issue-01.md"
ISSUE_01_SUBJECT_LINE: str = "Subject: The Steep Club opens Monday"
ISSUE_01_PREVIEW_LINE: str = (
    "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free."
)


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


# --- check_preview (rule 2) -------------------------------------------------


def test_good_issue_preview_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_preview(issue) == []


def test_preview_of_exactly_90_characters_is_allowed() -> None:
    preview_line_90: str = (
        "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free now."
    )
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_PREVIEW_LINE, preview_line_90)
    # setup check: the swap really happened, so this test is not just re-testing issue-01
    assert issue.splitlines()[1] == preview_line_90, "the 90-character preview should be the second line"
    assert check_preview(issue) == []


def test_preview_of_91_characters_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        ISSUE_01_PREVIEW_LINE,
        "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free, now.",
    )
    assert check_preview(issue) == ["is 91 characters, more than 90"]


def test_second_line_not_a_preview_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        ISSUE_01_PREVIEW_LINE,
        "Teaser: Your monthly tea box, chosen by our blenders. Founding members get the first box free.",
    )
    assert check_preview(issue) == ["line is missing"]
