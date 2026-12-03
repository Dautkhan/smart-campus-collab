"""Fictional rooms and bookings used by the demo and the tests.

Nothing here refers to real people, rooms or schedules.
Tuples are used so the shared data cannot be modified by accident.
"""
from datetime import datetime

from .models import Booking, Room

ROOMS = (
    Room("A-101", "Lecture Hall A-101", capacity=80),
    Room("B-204", "Seminar Room B-204", capacity=30),
    Room("C-310", "Lab C-310", capacity=24, blocked=True,
         blocked_reason="maintenance"),
)

BOOKINGS = (
    Booking("A-101", datetime(2026, 12, 10, 9, 0), datetime(2026, 12, 10, 10, 30),
            owner="Study Group Alpha"),
    Booking("A-101", datetime(2026, 12, 10, 13, 0), datetime(2026, 12, 10, 14, 0),
            owner="Robotics Club"),
    Booking("B-204", datetime(2026, 12, 10, 11, 0), datetime(2026, 12, 10, 12, 0),
            owner="Debate Society"),
)
