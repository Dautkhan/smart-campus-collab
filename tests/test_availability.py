"""Acceptance tests AC1-AC6 for the Smart Campus checker (fictional data)."""
import copy
from datetime import datetime

import pytest

from smart_campus.availability import check_availability
from smart_campus.data import BOOKINGS, ROOMS

NOW = datetime(2026, 12, 3, 9, 0)  # fixed clock for reproducible results
DAY = datetime(2026, 12, 10)


def at(hour, minute=0):
    return DAY.replace(hour=hour, minute=minute)


def check(room, start, duration):
    return check_availability(room, start, duration, rooms=ROOMS, bookings=BOOKINGS, now=NOW)


# AC1 - start time is in the future
def test_ac1_start_in_past_is_rejected():
    result = check("A-101", datetime(2026, 12, 1, 10, 0), 60)
    assert not result.available
    assert result.message == "Start time must be in the future."


# AC2 - duration is > 0 and <= 120 minutes
def test_ac2_duration_zero_is_rejected():
    result = check("A-101", at(11), 0)
    assert not result.available


def test_ac2_duration_120_is_accepted():
    result = check("A-101", at(10, 30), 120)
    assert result.available


def test_ac2_duration_over_limit_is_rejected():
    result = check("A-101", at(11), 121)
    assert not result.available


# AC3 - overlapping bookings are unavailable
def test_ac3_overlap_is_unavailable():
    result = check("A-101", at(10), 60)  # overlaps 09:00-10:30
    assert not result.available
    assert "already booked 09:00-10:30" in result.message


def test_ac3_adjacent_interval_is_available():
    result = check("A-101", at(10, 30), 30)  # starts exactly when booking ends
    assert result.available


# AC4 - blocked room is unavailable
def test_ac4_blocked_room_is_unavailable():
    result = check("C-310", at(11), 60)
    assert not result.available
    assert "blocked" in result.message


# AC5 - result is clear; bookings remain unchanged
def test_ac5_bookings_unchanged_after_checks():
    before = copy.deepcopy(BOOKINGS)
    for room, start, duration in [("A-101", at(10), 60), ("A-101", at(11), 121),
                                  ("B-204", at(11, 30), 30), ("C-310", at(11), 60)]:
        check(room, start, duration)
    assert BOOKINGS == before


# AC6 - invalid inputs show understandable feedback
@pytest.mark.parametrize("bad", ["60", 1.5, None, True])
def test_ac6_non_integer_duration_has_clear_message(bad):
    result = check("A-101", at(11), bad)
    assert not result.available
    assert result.message == "Duration must be a whole number of minutes."


def test_ac6_unknown_room_has_clear_message():
    result = check("Z-999", at(11), 60)
    assert not result.available
    assert result.message == "Room Z-999 was not found."
