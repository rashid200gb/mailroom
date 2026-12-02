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
MAIN_LINK_START: str = "](https://"     # rule 4: a main link is [text](https://...)
INSECURE_LINK_START: str = "](http://"  # rule 4: an http link counts as a link, but is a problem
EXPECTED_MAIN_LINKS: int = 1            # rule 4: exactly one main link
FOOTER_LINE_1_START: str = "You're getting this because"     # rule 5: straight apostrophe
FOOTER_LINE_2_TEXT: str = "Unsubscribe: {{unsubscribe_url}}"  # rule 5: anywhere in the last line
FOOTER_LINES: int = 2                   # rule 5: the footer is the last two non-blank lines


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


def count_occurrences(text: str, part: str) -> int:
    """Promise: count how many times `part` appears in `text`.

    Splitting at `part` cuts the text into one more piece than there are matches.
    """
    pieces: list[str] = text.split(part)
    return len(pieces) - 1


def check_link(issue_text: str) -> list[str]:
    """Promise: give back every problem with the main link (rule 4); [] means fine."""
    https_links: int = count_occurrences(issue_text, MAIN_LINK_START)
    http_links: int = count_occurrences(issue_text, INSECURE_LINK_START)
    all_links: int = https_links + http_links
    if all_links == 0:
        return ["main link is missing"]
    if all_links != EXPECTED_MAIN_LINKS:
        return [f"found {all_links} main links, expected exactly {EXPECTED_MAIN_LINKS}"]
    if http_links > 0:
        return ["main link must start with https://"]
    return []


def non_blank_lines(lines: list[str]) -> list[str]:
    """Promise: give back only the lines that are not empty, in the same order."""
    kept: list[str] = []
    for line in lines:
        if line != "":
            kept.append(line)
    return kept


def check_footer(issue_text: str) -> list[str]:
    """Promise: give back every problem with the sign-off and footer (rule 5), in that order; [] means fine."""
    lines: list[str] = non_blank_lines(issue_text.splitlines())
    count: int = len(lines)
    sign_off_index: int = count - FOOTER_LINES - 1   # rule 5: the line just above the footer
    footer_1_index: int = count - FOOTER_LINES       # rule 5: second-to-last non-blank line
    footer_2_index: int = count - 1                  # rule 5: last non-blank line
    problems: list[str] = []
    if sign_off_index < 0 or MAIN_LINK_START in lines[sign_off_index]:
        problems.append("sign-off is missing before the footer")
    if footer_1_index < 0 or not lines[footer_1_index].startswith(FOOTER_LINE_1_START):
        problems.append("footer line \"" + FOOTER_LINE_1_START + "...\" is missing")
    if footer_2_index < 0 or FOOTER_LINE_2_TEXT not in lines[footer_2_index]:
        problems.append("footer line with \"" + FOOTER_LINE_2_TEXT + "\" is missing")
    return problems
