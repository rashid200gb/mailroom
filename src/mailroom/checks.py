# checks.py: one check per rule in docs/email-rules.md
#
# Each check gives back a list of problems; [] means the rule is met. Nothing here prints.
# tests/test_checks.py tests these functions. Run the tests with:  uv run pytest

MAX_SUBJECT_LENGTH: int = 50   # rule 1: counted after the "Subject: " label
SUBJECT_LABEL: str = "Subject: "


def check_subject(issue_text: str) -> list[str]:
    """Promise: give back every problem with the subject line (rule 1); [] means fine."""
    lines: list[str] = issue_text.splitlines()
    if len(lines) == 0 or not lines[0].startswith(SUBJECT_LABEL):
        return ["line is missing"]
    subject_length: int = len(lines[0]) - len(SUBJECT_LABEL)
    if subject_length > MAX_SUBJECT_LENGTH:
        return [f"is {subject_length} characters, more than {MAX_SUBJECT_LENGTH}"]
    return []
