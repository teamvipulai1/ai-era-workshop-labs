"""Date helpers for sprint reports."""
import datetime


def days_between(a: str, b: str) -> int:
    """Whole days from ISO date a to b (positive if b is later)."""
    da = datetime.date.fromisoformat(a)
    db = datetime.date.fromisoformat(b)
    return (db - da).days


def add_business_days(start: str, n: int) -> str:
    """Add n business days (Mon-Fri) to an ISO date, return ISO date.

    BUG lives in this function - can AI-generated tests find it?
    """
    d = datetime.date.fromisoformat(start)
    added = 0
    while added < n:
        d = d + datetime.timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return d.isoformat()


def sprint_end(start: str, length_days: int = 14) -> str:
    """Last calendar day of a sprint starting at `start`."""
    d = datetime.date.fromisoformat(start)
    if length_days < 1:
        raise ValueError("length_days must be >= 1")
    return (d + datetime.timedelta(days=length_days - 1)).isoformat()
