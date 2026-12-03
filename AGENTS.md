# AGENTS.md — mailroom

Read this whole file before doing anything in this repository. It applies to every AI coding
agent (Claude Code, Codex, Cursor, Copilot, etc.).

## 1. What this project is

- **Name:** `mailroom` (the app's command is `mailroom`)
- **Owner / learner:** Rashid Mahmood Sajid (comfortable in English and Urdu).
- **Purpose:** a *learning* project. We are learning programming fundamentals by building it,
  following **Chapter 13 — Programming Fundamentals in the AI Era** of *The AI Agent Factory*
  (Panaversity): https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/
- **Language:** Python only (the book also shows TypeScript; ignore it here).
- **What the app does:** a small newsletter tool. It reads the practice subscriber list
  (`data/subscribers.csv`), checks a newsletter issue against the five rules in
  `docs/email-rules.md`, and sends it, one email per subscriber with their first name filled in,
  only to the pretend local mail server (`localhost:8025`). Commands: `count`,
  `next-monday <YYYY-MM-DD>`, `check <issue file>`, `send <issue file>` (see README.md).
  The learner describes each new feature. Do not invent features or "helpful" extras — build
  only what is asked.

The goal is that **the learner understands every line**, not that the code gets written fast.

## 2. Where the learner is in the course

Covered so far: **lessons 13.1–13.11.**

| Lesson | Topic | Status |
|---|---|---|
| 13.1 | You read, the agent writes | ✅ covered |
| 13.2 | The workbench (uv, Python, Pyright) | ✅ covered |
| 13.3 | Values, types and variables | ✅ covered |
| 13.4 | Decisions and repetition (`if`/`elif`/`else`, `for`) | ✅ covered |
| 13.5 | Two conditions (`and`/`or`/`not`), empty values (`None`, `""`, `[]`), `while` loops | ✅ covered |
| 13.6 | Functions: the signature is the contract (type-labelled params and return) | ✅ covered |
| 13.7 | Lists and dictionaries (`list[...]`, `dict[str, ...]`, records, `.get()`, `len()`, indexing from 0, `KeyError`/`IndexError`, `sorted()` with `key=` and `reverse=True`) | ✅ covered |
| 13.8 | Text from a file | ✅ covered |
| 13.9 | Dates | ✅ covered |
| 13.10 | When it breaks: reading an error | ✅ covered |
| 13.11 | Tests first: the TDG loop (pytest) | ✅ covered |
| 13.12 | Judgment | ⏳ not yet |
| 13.13 | How today's tools realize it | ⏳ not yet |
| Lab 13 | Choices that last (adds ruff) | ⏳ not yet |

**Update this table** (and the line above it) whenever the learner says they have finished a
new lesson, and commit that change.

### Allowed concepts (use freely)

- Values and types: `int`, `float`, `str`, `bool`, `None`; variables with type labels
  (`total: float = 0.0`).
- f-strings and `print()`.
- `if` / `elif` / `else`; comparison operators; `and`, `or`, `not`.
- `for` loops over lists / dict items; `range()`; `while` loops.
- Functions with **full type labels** on every parameter and return (`def f(x: int) -> str:`).
- `list[T]`, `dict[K, V]`, a dict used as a record (`inv["status"]`), `.get()`, `len()`,
  indexing, `.append()`, `sorted(..., key=..., reverse=True)`.
- `uv run`, `uv run pyright`.
- `import sys` and `sys.argv` to read words typed after the command
  (`sys.argv[1]` is the first one, always a `str`).
- pytest: test files in `tests/`, `def test_...() -> None:` functions with `assert`,
  run with `uv run pytest`; the TDG loop (tests and expected answers first, then the code).
- Dates: `from datetime import date, timedelta`; `date(year, month, day)`, `date + timedelta(days=n)`,
  `.weekday()` (Monday is 0), comparing dates with `<` / `<=`; reading `DD/MM/YYYY` text with
  `.split("/")` and `int()`. Functions take the date as a parameter and never read today's date.
- List comprehensions: `[expression for item in some_list]`, the one-line form of
  `new = []` + `for` + `.append()` (same order, same number of items; `[]` in gives `[]` out).
- `+` between two lists joins them into one longer list, keeping the order
  (`["a"] + ["b"]` gives `["a", "b"]`).
- Text tools: `text.replace(old, new)` gives back a new text with every `old` swapped for `new`
  (the original is unchanged; no match means no change and no error);
  `line.startswith(start)` gives `True` or `False`.
- Text from a file: `with open(path, encoding="utf-8") as file:` and `file.read()` to get the
  whole file as one `str`; `.splitlines()` and `.split(",")` to cut it into lines and fields.
- `in` / `not in` as a test: `part in text` is `True` when `text` contains `part`;
  `item in some_list` is `True` when one item equals `item` exactly. (Different from `for x in ...`.)
- `\"` inside a `"..."` string puts a real `"` character in the text
  (`"say \"hi\""` is the text `say "hi"`); `\n` inside a string starts a new line.
- Email (standard library): `from email.message import EmailMessage`; set headers like a dict
  (`message["To"] = ...`), `message.set_content(body)` (the body is stored ending with `\n`),
  `message.get_content()`, a missing header reads as `None`.
  `import smtplib`; `with smtplib.SMTP(host, port) as server:` and `server.send_message(message)`.
  Only ever to the pretend local server (`localhost:8025`, run with
  `uv run python -m aiosmtpd -n -l localhost:8025`). Tests never connect to a mail server.
- Errors: read a traceback from the bottom up (last line = what, line above = where);
  `try:` / `except SomeError:` naming the exact error expected (never a catch-everything `except`);
  in tests, `with pytest.raises(SomeError):` (passes only if exactly that error is raised).

### Not yet taught — do NOT use without teaching first

File writing, CSV/JSON modules, `datetime.strptime`, raising your own errors (`raise`), `sys.exit`,
classes, `@dataclass`, `TypedDict`, `Enum`, dict/set comprehensions,
comprehensions with `if`, `lambda` (except a tiny `key=` in `sorted()` *after explaining it*), generators,
decorators, `async`, third-party libraries, `import` of anything beyond what is already in the repo.

## 3. The teaching rule (most important)

**If a task needs a concept that is not in the "Allowed" list, STOP and teach it first.**

1. Say plainly: "This needs a new concept: **X** (it's lesson 13.N in the book)" — or say it is
   outside Chapter 13.
2. Teach it with **PRIMM-AI+** (section 4) using a tiny standalone example, *not* the project code.
3. Only after the learner says they understand, use it in the project.
4. Prefer a solution that uses only allowed concepts whenever one exists, even if it is longer.

Never slip a new concept into a large diff where the learner might not notice it.

## 4. How we learn: PRIMM-AI+

Every new piece of code goes through these five steps. The agent is a partner at each one.

| Step | Learner does | Agent does |
|---|---|---|
| **Predict** | Guesses what the code will print / return before it runs. | Shows the code, asks for a prediction, **stays quiet** — does not give the answer. |
| **Run** | Runs it (`uv run ...`) and sees the real output. | Runs it or tells the learner the exact command. |
| **Investigate** | Compares the guess with the real output, asks why. | Explains line by line *on request*; answers "what would break this?" |
| **Modify** | Changes one thing, predicts again, runs again. | Makes exactly the edit the learner describes — nothing more. |
| **Make** | Writes a spec for their own version. | Builds it to that spec; the learner verifies it. |

AI+ rules: the agent is always available as a reading partner, and **nothing is accepted on
faith** — every claim is checked by running the code (and, from 13.11 on, by tests).

## 5. How to work in this repo

- **Small steps.** One small feature per change. Keep functions short.
- **Explain before you write** anything non-trivial: say what you plan and why, then wait for a "go".
- **Plain language.** Avoid jargon; when a term is needed, define it in one line. Urdu
  explanations are welcome if the learner asks.
- **Show the commands** you run so the learner can repeat them.
- After every code change run:
  ```bash
  uv run mailroom count   # it still runs
  uv run pytest           # all tests pass
  uv run pyright          # strict mode must report 0 errors
  ```
- Name the *choices* (rules) in the code clearly — e.g. what counts as "late" — so they can be
  read and questioned. Rules belong in clearly named variables or functions, not hidden inside
  long expressions.
- One module per job.
- Only the commands module prints.
- Do not add dependencies, config, CI, or tools without asking.
- Commit only when the learner asks. Use short, clear commit messages.
- Undo a bad merge with a revert pull request, then add the test that would have caught it.

## 6. Workbench

- **Python:** 3.15 (pinned in `.python-version`; `requires-python = ">=3.15"`).
- **Package/project manager:** [uv](https://docs.astral.sh/uv/). Never use `pip` directly.
- **Type checker:** Pyright in **strict** mode (configured in `pyproject.toml` under
  `[tool.pyright]`). Every function needs type labels; a missing label is an error.
- **Linter:** none yet (ruff arrives in Lab 13). **Tests:** pytest (`uv run pytest`).

Common commands:

```bash
uv sync                    # create .venv and install dev tools
uv run mailroom            # run the app (calls main() in src/mailroom/commands.py)
uv run pytest              # run the tests in tests/
uv run python path/to/file.py
uv run pyright             # type-check
uv add <package>           # ONLY with the learner's permission
```

## 7. Project layout

```
mailroom/
├── AGENTS.md              # this file
├── CLAUDE.md              # points to AGENTS.md
├── README.md
├── pyproject.toml         # project metadata, dev deps, pyright config
├── .python-version        # 3.15
├── uv.lock                # locked dependencies (commit it)
├── data/
│   └── subscribers.csv    # practice data
├── docs/
│   └── email-rules.md     # the five rules every newsletter issue must follow
├── issues/
│   ├── issue-01.md        # a sample issue that follows every rule
│   └── issue-02-broken.md # issue-01 with three mistakes (subject, greeting, link)
├── tests/                 # run all with: uv run pytest
│   ├── test_subscribers.py # tests for subscribers.py
│   ├── test_checks.py     # tests for checks.py (one group per rule)
│   ├── test_issue.py      # tests for issue.py
│   └── test_mailer.py     # tests for mailer.py (no network: never connects)
└── src/
    └── mailroom/
        ├── __init__.py    # empty: marks the folder as a package
        ├── commands.py    # main() entry point; the only module that prints
        ├── subscribers.py # read and count subscribers; dates
        ├── checks.py      # one check per rule in docs/email-rules.md
        ├── issue.py       # read_issue, check_issue: every rule, problems in rule order
        └── mailer.py      # build and send emails, only to localhost:8025
```

## 8. Repository

- GitHub: `rashid200gb/mailroom`, default branch `main`.
- Do not commit `.venv/`, `__pycache__/`, secrets, or `.env` files.
