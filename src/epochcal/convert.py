"""Core timestamp conversion logic for epochcal.

Pure functions only, no third-party dependencies. All time arithmetic uses the
standard library ``datetime`` module so the tool works fully offline.
"""

from __future__ import annotations

import datetime as dt
import re
from typing import List, Optional

# Match 10..19 digit integers (seconds / ms / us / ns style epoch values).
_TIMESTAMP_RE = re.compile(r"\b\d{10,19}\b")


def detect_unit(value: str) -> str:
    """Return the inferred epoch unit for an integer-like string.

    Returns one of ``"s"`` (seconds), ``"ms"`` (milliseconds), ``"us"``
    (microseconds) or ``"ns"`` (nanoseconds).
    """

    s = str(value).strip()
    if not s.lstrip("-").isdigit():
        raise ValueError(f"not an integer timestamp: {value!r}")
    digits = len(s.lstrip("-"))
    if digits <= 10:
        return "s"
    if digits <= 13:
        return "ms"
    if digits <= 16:
        return "us"
    return "ns"


def epoch_to_seconds(value: str) -> float:
    """Convert an epoch value (any common unit) to floating-point seconds."""

    s = str(value).strip()
    unit = detect_unit(s)
    number = float(s)
    if unit == "s":
        return number
    if unit == "ms":
        return number / 1000.0
    if unit == "us":
        return number / 1_000_000.0
    return number / 1_000_000_000.0


def format_epoch(epoch: float, utc: bool = False) -> str:
    """Render an epoch in seconds as a readable local or UTC string."""

    if utc:
        d = dt.datetime.fromtimestamp(epoch, dt.timezone.utc)
        return d.strftime("%Y-%m-%d %H:%M:%S UTC")
    d = dt.datetime.fromtimestamp(epoch).astimezone()
    tz = d.strftime("%z") or "local"
    return d.strftime("%Y-%m-%d %H:%M:%S") + f" {tz}"


def now_epoch(ms: bool = False) -> str:
    """Return the current moment as an epoch string."""

    now = dt.datetime.now().timestamp()
    if ms:
        return str(int(round(now * 1000)))
    return str(int(now))


def parse_datetime(text: str) -> float:
    """Parse an ISO-8601 or ``YYYY-MM-DD HH:MM:SS`` string into epoch seconds.

    Naive datetimes are interpreted in the host local timezone.
    """

    s = str(text).strip()
    s = s.replace("T", " ")
    try:
        d = dt.datetime.fromisoformat(s)
    except ValueError as exc:
        raise ValueError(f"unrecognized datetime: {text!r}") from exc
    if d.tzinfo is None:
        d = d.astimezone().replace(tzinfo=None)
    return d.timestamp()


def extract_timestamps(text: str) -> List[str]:
    """Extract distinct epoch-like numbers from free text, order preserved."""

    seen = set()
    result: List[str] = []
    for match in _TIMESTAMP_RE.finditer(text or ""):
        token = match.group(0)
        if token not in seen:
            seen.add(token)
            result.append(token)
    return result


def humanize_delta(epoch: float, now: Optional[float] = None) -> str:
    """Describe the gap between ``epoch`` and now in a short human phrase."""

    if now is None:
        now = dt.datetime.now().timestamp()
    diff = now - epoch
    future = diff < 0
    diff = abs(diff)

    if diff < 60:
        amount, unit = int(round(diff)), "second"
    elif diff < 3600:
        amount, unit = int(round(diff / 60)), "minute"
    elif diff < 86400:
        amount, unit = int(round(diff / 3600)), "hour"
    else:
        amount, unit = int(round(diff / 86400)), "day"
    if amount != 1:
        unit += "s"
    return f"in {amount} {unit}" if future else f"{amount} {unit} ago"
