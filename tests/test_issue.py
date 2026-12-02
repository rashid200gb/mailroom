# tests/test_issue.py: tests for src/mailroom/issue.py
#
# Run:  uv run pytest
#
# The broken example is issues/issue-01.md with three lines changed. A silent .replace
# would make the problem list shorter than expected, so the test would fail loudly.

from mailroom.issue import check_issue

ISSUE_01_PATH: str = "issues/issue-01.md"


def read_issue(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        return file.read()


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
