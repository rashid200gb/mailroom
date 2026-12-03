# mailroom

A small newsletter tool, built as a learning project while working through
**Chapter 13: Programming Fundamentals in the AI Era** of *The AI Agent Factory*
(Panaversity), using the PRIMM-AI+ method and tests first (TDG).

Mailroom reads a practice subscriber list (`data/subscribers.csv`, 24 people, all
`example.com` addresses), checks a newsletter issue against five written rules
(`docs/email-rules.md`), and sends it, but **only to a pretend mail server on your
own computer** (`localhost:8025`). Nothing is ever delivered to a real inbox.

## Requirements

- [uv](https://docs.astral.sh/uv/) (it installs Python 3.15 for you)

```bash
uv sync    # create .venv and install the dev tools (pytest, pyright, aiosmtpd)
```

## The four commands

### `count`: how many subscribers

```
$ uv run mailroom count
24
```

### `next-monday <YYYY-MM-DD>`: the first Monday of the next month

The date is always typed in. Mailroom never reads today's date.

```
$ uv run mailroom next-monday 2026-12-31
2027-01-04

$ uv run mailroom next-monday 2026-02-31
Not a valid date: 2026-02-31 (use YYYY-MM-DD, e.g. 2026-12-31)
```

### `check <issue file>`: check an issue against the five rules

```
$ uv run mailroom check issues/issue-01.md
No problems found.
```

`issues/issue-02-broken.md` has three mistakes (a 51-character subject, `Hi there,`
instead of `Hi {{first_name}},`, and no main link). Every problem is listed, in rule order:

```
$ uv run mailroom check issues/issue-02-broken.md
subject is 51 characters, more than 50
greeting does not use {{first_name}}
main link is missing
```

The five rules (full text in [docs/email-rules.md](docs/email-rules.md)):

1. First line `Subject: ...`, 50 characters or fewer (not counting the label).
2. Second line `Preview: ...`, 90 characters or fewer (not counting the label).
3. The greeting uses `{{first_name}}`.
4. Exactly one main link, `[Button text](https://...)`.
5. A sign-off, then the two-line footer (`You're getting this because...` and
   `Unsubscribe: {{unsubscribe_url}}`).

### `send <issue file>`: send to every subscriber (practice server only)

The issue is checked first. If there is any problem, nothing is sent:

```
$ uv run mailroom send issues/issue-02-broken.md
subject is 51 characters, more than 50
greeting does not use {{first_name}}
main link is missing
Not sent.
```

If it passes, each subscriber gets their own email, greeted by their own first name
(`Hi Ayesha,` ... `Hi Jonas,`):

```
$ uv run mailroom send issues/issue-01.md
Sent to 24 subscribers.
```

If the practice server isn't running:

```
Cannot reach the practice mail server at localhost:8025.
Start it with: uv run python -m aiosmtpd -n -l localhost:8025
Not sent.
```

`{{unsubscribe_url}}` and `{{company_address}}` are not filled in yet.

## Starting the practice mail server

In a **second terminal**, in the project folder, start the server and leave it running:

```bash
uv run python -m aiosmtpd -n -l localhost:8025
```

It delivers nothing. It prints every message it receives (`MESSAGE FOLLOWS` ...
`END MESSAGE`), so you can see exactly what would have been sent. Stop it with Ctrl+C.

## Tests and type-checking

```bash
uv run pytest     # all passing
uv run pyright    # strict mode: 0 errors
```

No test connects to a mail server. Sending is checked by a real run against the
practice server.

## Releases

- **[v1.0](https://github.com/rashid200gb/mailroom/releases/tag/v1.0)**: count,
  next-monday, check, send to the practice server, friendly error messages.
- **[v1.0.1](https://github.com/rashid200gb/mailroom/releases/tag/v1.0.1)**: a
  deliberate practice exercise in undoing a bad merge:
  1. **[PR #1](https://github.com/rashid200gb/mailroom/pull/1)** changed the preview
     check to accept a `Preview:` line anywhere in the issue (rule 2 says line 2).
     All existing tests still passed. A real check on an issue with the preview on line 5
     said `No problems found.`, and the email would have had the Preview line in its body.
  2. **[PR #2](https://github.com/rashid200gb/mailroom/pull/2)** reverted it with
     `git revert`, as a pull request, without rewriting history.
  3. **[PR #3](https://github.com/rashid200gb/mailroom/pull/3)** added the test that
     would have caught it: it fails on the bad merge and passes now.

## Project layout

```
src/mailroom/
├── commands.py     # the four commands; the only module that prints
├── subscribers.py  # read the subscriber list, dates
├── checks.py       # one check per rule
├── issue.py        # read an issue, check it against every rule
└── mailer.py       # build and send emails (localhost:8025 only)
tests/              # pytest tests for each module
docs/email-rules.md # the five rules
issues/             # issue-01.md follows every rule; issue-02-broken.md has three mistakes
data/subscribers.csv
```

See [AGENTS.md](AGENTS.md) for the rules any AI coding agent must follow in this repo.
