"""Command-line entry point.

Example:
    python -m smart_campus.cli --room A-101 --start 2026-12-10T11:00 \
        --duration 60 --now 2026-12-03T09:00
"""
import argparse
from datetime import datetime

from .availability import check_availability
from .data import BOOKINGS, ROOMS


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Smart Campus Room Availability Checker")
    parser.add_argument("--room", required=True)
    parser.add_argument("--start", required=True, help="ISO time, e.g. 2026-12-10T11:00")
    parser.add_argument("--duration", required=True, type=int, help="minutes")
    parser.add_argument("--now", help="fixed 'current time' for reproducible demos")
    args = parser.parse_args(argv)

    now = datetime.fromisoformat(args.now) if args.now else datetime.now()
    result = check_availability(
        args.room,
        datetime.fromisoformat(args.start),
        args.duration,
        rooms=ROOMS,
        bookings=BOOKINGS,
        now=now,
    )
    status = "AVAILABLE" if result.available else "NOT AVAILABLE"
    print(f"[{status}] {result.message}")
    return 0 if result.available else 1


if __name__ == "__main__":
    raise SystemExit(main())
