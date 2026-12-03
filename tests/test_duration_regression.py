"""Regression tests for issue #2: a 121-minute request (fix from issue #1)."""
import copy
from datetime import datetime

from smart_campus.availability import check_availability
from smart_campus.data import BOOKINGS, ROOMS

NOW = datetime(2026, 12, 3, 9, 0)
START = datetime(2026, 12, 10, 10, 30)  # free slot in A-101 until 13:00


def check(duration):
    return check_availability("A-101", START, duration, rooms=ROOMS, bookings=BOOKINGS, now=NOW)


def test_121_minutes_rejected_with_clear_message():
    result = check(121)
    assert not result.available
    assert result.message == (
        "Duration is too long: 121 minutes requested, the maximum is 120 minutes."
    )


def test_120_minutes_still_accepted():
    assert check(120).available


def test_bookings_unchanged_after_121_minute_check():
    before = copy.deepcopy(BOOKINGS)
    check(121)
    assert BOOKINGS == before
