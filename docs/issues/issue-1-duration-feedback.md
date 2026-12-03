---
title: "Improve feedback for invalid duration > 120 minutes"
labels: [bug, ux, validation, priority:medium]
assignee: Seitzhapar Dautkhan (author)
related: "#2"
---

## Problem
When a user asks for a room for more than 120 minutes, the checker answers
only `Invalid duration.` The user is not told what was wrong or what the limit is.

## Steps to reproduce
```bash
python -m smart_campus.cli --room A-101 --start 2026-12-10T11:00 --duration 121 --now 2026-12-03T09:00
```

## Current behaviour
`[NOT AVAILABLE] Invalid duration.`

## Expected behaviour
The request is still rejected, but the message names the requested duration
and the limit, e.g.
`Duration is too long: 121 minutes requested, the maximum is 120 minutes.`

## Acceptance criteria
- [ ] A 121-minute request is rejected (AC2) with a message that contains the requested value and the 120-minute limit (AC6).
- [ ] A 120-minute request is still accepted (AC2 boundary).
- [ ] Booking decisions and `smart_campus/data.py` are unchanged (AC5).
- [ ] All existing tests pass.

## Out of scope
The message for duration 0 / negative values (separate follow-up issue if needed).
