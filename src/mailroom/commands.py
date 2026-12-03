import sys
from datetime import date
from email.message import EmailMessage

from mailroom.issue import check_issue, read_issue
from mailroom.mailer import FROM_ADDRESS, SMTP_HOST, SMTP_PORT, build_message, fill_first_name, send_messages
from mailroom.subscribers import (
    SUBSCRIBERS_FILE,
    count_emails,
    first_monday_of_next_month,
    parse_year_month_day,
    read_subscribers,
    subscriber_records,
)

USAGE: str = (
    "Usage: mailroom count | mailroom next-monday <YYYY-MM-DD> "
    "| mailroom check <issue file> | mailroom send <issue file>"
)
BAD_DATE_HINT: str = "(use YYYY-MM-DD, e.g. 2026-12-31)"


def main() -> None:
    if len(sys.argv) < 2:
        print(USAGE)
        return
    command: str = sys.argv[1]
    if command == "count":
        text: str = read_subscribers(SUBSCRIBERS_FILE)
        print(count_emails(text))
    elif command == "next-monday":
        if len(sys.argv) < 3:
            print(USAGE)
            return
        date_text: str = sys.argv[2]
        try:
            run_date: date = parse_year_month_day(date_text)
        except ValueError:
            print(f"Not a valid date: {date_text} {BAD_DATE_HINT}")
            return
        except IndexError:
            print(f"Not a valid date: {date_text} {BAD_DATE_HINT}")
            return
        print(first_monday_of_next_month(run_date))
    elif command == "check":
        if len(sys.argv) < 3:
            print(USAGE)
            return
        path: str = sys.argv[2]
        try:
            issue_text: str = read_issue(path)
        except FileNotFoundError:
            print(f"Cannot find the issue file: {path}")
            return
        problems: list[str] = check_issue(issue_text)
        if len(problems) == 0:
            print("No problems found.")
        for problem in problems:
            print(problem)
    elif command == "send":
        if len(sys.argv) < 3:
            print(USAGE)
            return
        path: str = sys.argv[2]
        try:
            issue_text: str = read_issue(path)
        except FileNotFoundError:
            print(f"Cannot find the issue file: {path}")
            return
        problems: list[str] = check_issue(issue_text)
        if len(problems) > 0:
            for problem in problems:
                print(problem)
            print("Not sent.")
            return
        records: list[dict[str, str]] = subscriber_records(read_subscribers(SUBSCRIBERS_FILE))
        messages: list[EmailMessage] = [
            build_message(fill_first_name(issue_text, record["first_name"]), record["email"], FROM_ADDRESS)
            for record in records
        ]
        try:
            send_messages(messages)
        except ConnectionRefusedError:
            print(f"Cannot reach the practice mail server at {SMTP_HOST}:{SMTP_PORT}.")
            print(f"Start it with: uv run python -m aiosmtpd -n -l {SMTP_HOST}:{SMTP_PORT}")
            print("Not sent.")
            return
        print(f"Sent to {len(messages)} subscribers.")
    else:
        print(f"Unknown command: {command}")
