import datetime as dt

from agentlogs.collector.datetime import parse_utc_datetime
from agentlogs.collector.export.session_logs import parse_created


def test_parse_created_preserves_milliseconds():
    # At this date, converting through float seconds loses a microsecond.
    expected = dt.datetime(2500, 1, 1, microsecond=123_000, tzinfo=dt.timezone.utc)
    assert parse_created(16_725_225_600_123) == expected
    assert parse_created("16725225600123") == expected


def test_parse_created_seconds_iso_and_none():
    expected = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
    assert parse_created(1_704_067_200) == expected
    assert parse_created("2024-01-01T00:00:00Z") == expected
    assert parse_created(None) is None


def test_parse_utc_datetime():
    expected = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
    parsed = parse_utc_datetime("2024-01-01T05:30:00+05:30")
    assert parsed == expected
    assert parsed.tzinfo is dt.timezone.utc
    assert parse_utc_datetime("2024-01-01T00:00:00") == expected
