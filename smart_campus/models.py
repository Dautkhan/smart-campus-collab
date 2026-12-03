"""Domain models for the Smart Campus Room Availability Checker.

All data used with these models is fictional.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Room:
    room_id: str
    name: str
    capacity: int
    blocked: bool = False
    blocked_reason: str = ""


@dataclass(frozen=True)
class Booking:
    room_id: str
    start: datetime
    end: datetime
    owner: str  # fictional booking owner


@dataclass(frozen=True)
class AvailabilityResult:
    available: bool
    message: str
