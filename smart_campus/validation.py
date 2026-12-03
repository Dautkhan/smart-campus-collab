"""Input validation for availability requests (AC1, AC2, AC6)."""
from datetime import datetime

MAX_DURATION_MINUTES = 120


class ValidationError(ValueError):
    """Raised when a request is invalid. The message is shown to the user."""


def validate_request(start: datetime, duration_minutes: int, now: datetime) -> None:
    if isinstance(duration_minutes, bool) or not isinstance(duration_minutes, int):
        raise ValidationError("Duration must be a whole number of minutes.")
    if start <= now:
        raise ValidationError("Start time must be in the future.")
    if duration_minutes <= 0 or duration_minutes > MAX_DURATION_MINUTES:
        raise ValidationError("Invalid duration.")
