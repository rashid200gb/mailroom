# mailer.py: build newsletter emails and send them, only to the pretend local server
#
# tests/test_mailer.py tests build_message and fill_first_name; send_messages is checked by a real run.
# Run the tests with:  uv run pytest

import smtplib
from email.message import EmailMessage

from mailroom.checks import FIRST_NAME_PLACEHOLDER, PREVIEW_LINE, SUBJECT_LABEL

SMTP_HOST: str = "localhost"   # only ever the pretend server on this computer
SMTP_PORT: int = 8025          # start it with: uv run python -m aiosmtpd -n -l localhost:8025
FROM_ADDRESS: str = "newsletter@example.com"


def subject_text(lines: list[str]) -> str:
    """Rule: the email subject is the first line without its "Subject: " label."""
    return lines[0].replace(SUBJECT_LABEL, "")


def body_text(lines: list[str]) -> str:
    """Rule: the body is every line after the Preview line, starting at the first non-blank one."""
    start: int = PREVIEW_LINE + 1
    while start < len(lines) and lines[start] == "":
        start += 1
    body: str = ""
    for index in range(start, len(lines)):
        body = body + lines[index] + "\n"
    return body


def build_message(issue_text: str, to_address: str, from_address: str) -> EmailMessage:
    """Promise: build one email from an issue: subject after "Subject: ", body after the Preview line."""
    lines: list[str] = issue_text.splitlines()
    message: EmailMessage = EmailMessage()
    message["To"] = to_address
    message["From"] = from_address
    message["Subject"] = subject_text(lines)
    message.set_content(body_text(lines))
    return message


def send_messages(messages: list[EmailMessage]) -> None:
    """Promise: hand every message to the pretend server at SMTP_HOST:SMTP_PORT, over one connection."""
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        for message in messages:
            server.send_message(message)


def fill_first_name(issue_text: str, first_name: str) -> str:
    """Promise: give back a copy of the issue with every {{first_name}} replaced by `first_name`."""
    return issue_text.replace(FIRST_NAME_PLACEHOLDER, first_name)
