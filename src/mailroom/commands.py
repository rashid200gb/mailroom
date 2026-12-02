import sys
from datetime import date

from mailroom.issue import check_issue, read_issue
from mailroom.subscribers import (
    SUBSCRIBERS_FILE,
    count_emails,
    first_monday_of_next_month,
    parse_year_month_day,
    read_subscribers,
)

USAGE: str = "Usage: mailroom count | mailroom next-monday <YYYY-MM-DD> | mailroom check <issue file>"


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
        run_date: date = parse_year_month_day(sys.argv[2])
        print(first_monday_of_next_month(run_date))
    elif command == "check":
        if len(sys.argv) < 3:
            print(USAGE)
            return
        problems: list[str] = check_issue(read_issue(sys.argv[2]))
        if len(problems) == 0:
            print("No problems found.")
        for problem in problems:
            print(problem)
    else:
        print(f"Unknown command: {command}")
