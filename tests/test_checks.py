# tests/test_checks.py: tests for src/mailroom/checks.py
#
# Run:  uv run pytest
#
# The broken examples are issues/issue-01.md with only one line changed.

from mailroom.checks import check_footer, check_greeting, check_link, check_preview, check_subject
from mailroom.issue import read_issue

ISSUE_01_PATH: str = "issues/issue-01.md"
ISSUE_01_SUBJECT_LINE: str = "Subject: The Steep Club opens Monday"
ISSUE_01_PREVIEW_LINE: str = (
    "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free."
)
ISSUE_01_GREETING_LINE: str = "Hi {{first_name}},"
ISSUE_01_SIGN_OFF_LINE: str = "Steep well,"
GREETING_PROBLEM: str = "greeting does not use {{first_name}}"
ISSUE_01_LINK_LINE: str = "[Join The Steep Club](https://kettlebird.example/steep-club)"
ISSUE_01_FOOTER_LINE_1: str = "You're getting this because you joined the Kettlebird Tea waitlist."
ISSUE_01_FOOTER_LINE_2: str = "Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}"
SIGN_OFF_PROBLEM: str = "sign-off is missing before the footer"
FOOTER_LINE_1_PROBLEM: str = "footer line \"You're getting this because...\" is missing"
FOOTER_LINE_2_PROBLEM: str = "footer line with \"Unsubscribe: {{unsubscribe_url}}\" is missing"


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


def test_preview_moved_below_greeting_is_missing() -> None:
    # Would have caught PR #1, which accepted a Preview line anywhere (rule 2 says line 2).
    issue: str = read_issue(ISSUE_01_PATH)
    issue = issue.replace(ISSUE_01_PREVIEW_LINE, "")
    issue = issue.replace(ISSUE_01_GREETING_LINE, ISSUE_01_GREETING_LINE + "\n" + ISSUE_01_PREVIEW_LINE)
    # setup check: the preview is still in the issue, just not on line 2
    lines: list[str] = issue.splitlines()
    assert ISSUE_01_PREVIEW_LINE in lines, "the preview line should still be in the issue"
    assert lines[1] != ISSUE_01_PREVIEW_LINE, "the preview line should no longer be line 2"
    assert check_preview(issue) == ["line is missing"]


# --- check_greeting (rule 3) ------------------------------------------------


def test_good_issue_greeting_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_greeting(issue) == []


def test_greeting_without_placeholder_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_GREETING_LINE, "Hi there,")
    assert check_greeting(issue) == [GREETING_PROBLEM]


def test_greeting_with_misspelled_placeholder_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_GREETING_LINE, "Hi {{firstname}},")
    assert check_greeting(issue) == [GREETING_PROBLEM]


def test_greeting_with_single_braces_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_GREETING_LINE, "Hi {first_name},")
    assert check_greeting(issue) == [GREETING_PROBLEM]


def test_placeholder_only_in_sign_off_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_GREETING_LINE, "Hi there,")
    issue = issue.replace(ISSUE_01_SIGN_OFF_LINE, "Steep well, {{first_name}}")
    # setup check: the placeholder really moved to the sign-off
    assert "Steep well, {{first_name}}" in issue.splitlines(), "the sign-off should now use {{first_name}}"
    assert check_greeting(issue) == [GREETING_PROBLEM]


def test_any_greeting_word_is_fine() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_GREETING_LINE, "Hello {{first_name}},")
    # setup check: the swap really happened, so this test is not just re-testing issue-01
    assert "Hello {{first_name}}," in issue.splitlines(), "the greeting should now start with Hello"
    assert check_greeting(issue) == []


# --- check_link (rule 4) ----------------------------------------------------
# A silent .replace here would leave issue-01 unchanged, which gives [] and makes
# every broken test below fail loudly, so these tests need no setup checks.


def test_good_issue_link_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_link(issue) == []


def test_link_line_removed_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_LINK_LINE, "")
    assert check_link(issue) == ["main link is missing"]


def test_second_link_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        "cancel in two clicks.",
        "cancel in two clicks. [Read the menu](https://kettlebird.example/menu)",
    )
    assert check_link(issue) == ["found 2 main links, expected exactly 1"]


def test_bare_url_does_not_count_as_a_link() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        ISSUE_01_LINK_LINE,
        "https://kettlebird.example/steep-club",
    )
    assert check_link(issue) == ["main link is missing"]


def test_http_link_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(
        "(https://kettlebird.example/steep-club)",
        "(http://kettlebird.example/steep-club)",
    )
    assert check_link(issue) == ["main link must start with https://"]


# --- check_footer (rule 5) --------------------------------------------------
# Most swaps here, if they silently failed, would leave issue-01 unchanged: that gives []
# and the test fails loudly. Test 6 depends on issue-01 ending with a line break, so it
# has a setup check.


def test_good_issue_footer_gives_no_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    assert check_footer(issue) == []


def test_footer_line_1_removed_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace(ISSUE_01_FOOTER_LINE_1, "")
    assert check_footer(issue) == [FOOTER_LINE_1_PROBLEM]


def test_wrong_unsubscribe_placeholder_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace("{{unsubscribe_url}}", "{{unsubscribe_link}}")
    assert check_footer(issue) == [FOOTER_LINE_2_PROBLEM]


def test_footer_lines_swapped_gives_both_footer_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    issue = issue.replace(ISSUE_01_FOOTER_LINE_1, "SWAP_MARKER")
    issue = issue.replace(ISSUE_01_FOOTER_LINE_2, ISSUE_01_FOOTER_LINE_1)
    issue = issue.replace("SWAP_MARKER", ISSUE_01_FOOTER_LINE_2)
    assert check_footer(issue) == [FOOTER_LINE_1_PROBLEM, FOOTER_LINE_2_PROBLEM]


def test_curly_apostrophe_gives_footer_line_1_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH).replace("You're", "You’re")
    assert check_footer(issue) == [FOOTER_LINE_1_PROBLEM]


def test_line_after_footer_gives_both_footer_problems() -> None:
    issue: str = read_issue(ISSUE_01_PATH) + "P.S. See you Monday!"
    # setup check: the P.S. really is a new last line, not glued onto the Unsubscribe line
    lines: list[str] = issue.splitlines()
    assert lines[len(lines) - 1] == "P.S. See you Monday!", "the P.S. should be the last line"
    assert check_footer(issue) == [FOOTER_LINE_1_PROBLEM, FOOTER_LINE_2_PROBLEM]


def test_sign_off_removed_gives_one_problem() -> None:
    issue: str = read_issue(ISSUE_01_PATH)
    issue = issue.replace("Steep well,", "")
    issue = issue.replace("The Kettlebird Tea team", "")
    assert check_footer(issue) == [SIGN_OFF_PROBLEM]
