# checks.py: one check per rule in docs/email-rules.md
#
# Each check gives back a list of problems; [] means the rule is met. Nothing here prints.
# tests/test_checks.py tests these functions. Run the tests with:  uv run pytest

MAX_SUBJECT_LENGTH: int = 50   # rule 1: counted after the "Subject: " label
SUBJECT_LABEL: str = "Subject: "
MAX_PREVIEW_LENGTH: int = 90   # rule 2: counted after the "Preview: " label
PREVIEW_LABEL: str = "Preview: "
PREVIEW_LINE: int = 1          # rule 2: the preview must be the second line (counting from 0)
FIRST_NAME_PLACEHOLDER: str = "{{first_name}}"   # rule 3: the greeting must contain this exactly


def check_subject(issue_text: str) -> list[str]:
    """Promise: give back every problem with the subject line (rule 1); [] means fine."""
    lines: list[str] = issue_text.splitlines()
    if len(lines) == 0 or not lines[0].startswith(SUBJECT_LABEL):
        return ["line is missing"]
    subject_length: int = len(lines[0]) - len(SUBJECT_LABEL)
    if subject_length > MAX_SUBJECT_LENGTH:
        return [f"is {subject_length} characters, more than {MAX_SUBJECT_LENGTH}"]
    return []


def check_preview(issue_text: str) -> list[str]:
    """Promise: give back every problem with the preview line (rule 2); [] means fine."""
    lines: list[str] = issue_text.splitlines()
    if len(lines) <= PREVIEW_LINE or not lines[PREVIEW_LINE].startswith(PREVIEW_LABEL):
        return ["line is missing"]
    preview_length: int = len(lines[PREVIEW_LINE]) - len(PREVIEW_LABEL)
    if preview_length > MAX_PREVIEW_LENGTH:
        return [f"is {preview_length} characters, more than {MAX_PREVIEW_LENGTH}"]
    return []


def find_greeting_line(lines: list[str]) -> str:
    """Rule: the greeting is the first non-blank line after the Preview line; "" if there is none."""
    for index in range(PREVIEW_LINE + 1, len(lines)):
        if lines[index] != "":
            return lines[index]
    return ""


def check_greeting(issue_text: str) -> list[str]:
    """Promise: give back every problem with the greeting line (rule 3); [] means fine."""
    greeting: str = find_greeting_line(issue_text.splitlines())
    if FIRST_NAME_PLACEHOLDER not in greeting:
        return ["greeting does not use " + FIRST_NAME_PLACEHOLDER]
    return []
