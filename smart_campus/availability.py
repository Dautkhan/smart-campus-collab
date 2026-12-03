"""Room availability decision (AC3, AC4, AC5)."""
from datetime import datetime, timedelta
from typing import Iterable

from .models import AvailabilityResult, Booking, Room
from .validation import ValidationError, validate_request


def _overlaps(start: datetime, end: datetime, booking: Booking) -> bool:
    # Half-open intervals: a booking ending at 10:30 does not block 10:30.
    return start < booking.end and booking.start < end


def check_availability(
    room_id: str,
    start: datetime,
    duration_minutes: int,
    *,
    rooms: Iterable[Room],
    bookings: Iterable[Booking],
    now: datetime,
) -> AvailabilityResult:
    """Return whether the room is free. Never modifies rooms or bookings."""
    try:
        validate_request(start, duration_minutes, now)
    except ValidationError as err:
        return AvailabilityResult(False, str(err))

    room = next((r for r in rooms if r.room_id == room_id), None)
    if room is None:
        return AvailabilityResult(False, f"Room {room_id} was not found.")
    if room.blocked:
        reason = f" ({room.blocked_reason})" if room.blocked_reason else ""
        return AvailabilityResult(False, f"Room {room_id} is blocked{reason} and unavailable.")

    end = start + timedelta(minutes=duration_minutes)
    for booking in bookings:
        if booking.room_id == room_id and _overlaps(start, end, booking):
            return AvailabilityResult(
                False,
                f"Room {room_id} is already booked "
                f"{booking.start:%H:%M}-{booking.end:%H:%M}.",
            )
    return AvailabilityResult(
        True, f"Room {room_id} is available {start:%Y-%m-%d %H:%M}-{end:%H:%M}."
    )
