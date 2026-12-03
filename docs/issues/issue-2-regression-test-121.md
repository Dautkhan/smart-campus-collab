---
title: "Add regression test for a 121-minute request"
labels: [test, regression, priority:medium]
assignee: Seitzhapar Dautkhan (author)
related: "#1"
---

## Problem
The current test for durations over the limit only checks that the room is
`not available`. It would still pass if the message became unclear again,
so the fix for #1 could silently regress.

## Expected behaviour
A focused test pins the exact behaviour for 121 minutes and the 120 / 121 boundary.

## Acceptance criteria
- [ ] Test: 121 minutes → not available, message equals the new text from #1.
- [ ] Test: 120 minutes → still available (boundary).
- [ ] Test: bookings are unchanged after a 121-minute check (AC5).
- [ ] Test runs in `python -m pytest` with fictional data only; no new dependencies.
