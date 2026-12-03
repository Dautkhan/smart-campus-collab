# Smart Campus Room Availability Checker

Course project for **AI-Driven Software Engineering (KBTU)**, Practice #13 —
Team Workflow and Collaboration. The checker answers one question:
*can room X be booked from time T for N minutes?*

All rooms, bookings and owners in this repository are **fictional**.

## Acceptance criteria

| ID  | Criterion |
|-----|-----------|
| AC1 | Start time is in the future. |
| AC2 | Duration is > 0 and ≤ 120 minutes. |
| AC3 | Overlapping bookings are unavailable. |
| AC4 | A blocked room is unavailable. |
| AC5 | The result is clear; bookings remain unchanged. |
| AC6 | Invalid inputs show understandable feedback. |

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run the tests

```bash
python -m pytest -v
```

## Try the checker

`--now` fixes the "current time" so the output is reproducible.

```bash
python -m smart_campus.cli --room A-101 --start 2026-12-10T11:00 --duration 60  --now 2026-12-03T09:00
python -m smart_campus.cli --room A-101 --start 2026-12-10T11:00 --duration 121 --now 2026-12-03T09:00
```

## Project layout

```
smart_campus/
  models.py        Room, Booking, AvailabilityResult
  data.py          fictional rooms and bookings (immutable tuples)
  validation.py    AC1, AC2, AC6 input checks
  availability.py  AC3, AC4, AC5 decision logic
  cli.py           command-line entry point
tests/             pytest acceptance tests
docs/              issues, PR description, review logs, agent task
```

## Workflow

Issue → branch (`fix/...`, `test/...`) → commits referencing the issue →
pull request into `main` → human review → tests green → merge.
Nobody pushes directly to `main`; see `AGENTS.md` for AI-agent rules.
