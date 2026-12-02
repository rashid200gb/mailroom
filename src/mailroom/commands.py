import sys

from mailroom.subscribers import SUBSCRIBERS_FILE, count_emails, read_subscribers


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: mailroom count | mailroom check <issue file>")
        return
    command: str = sys.argv[1]
    if command == "count":
        text: str = read_subscribers(SUBSCRIBERS_FILE)
        print(count_emails(text))
    else:
        print(f"Unknown command: {command}")
