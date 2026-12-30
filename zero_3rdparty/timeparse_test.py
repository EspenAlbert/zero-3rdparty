from datetime import timedelta

import pytest

from zero_3rdparty.timeparse import parse_duration


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("4w", timedelta(days=28)),
        ("26w", timedelta(weeks=26)),
        ("30d", timedelta(days=30)),
        ("24h", timedelta(hours=24)),
        (" 1w ", timedelta(weeks=1)),
        ("1h", timedelta(hours=1)),
    ],
)
def test_parse_duration(value: str, expected: timedelta) -> None:
    assert parse_duration(value) == expected


@pytest.mark.parametrize("value", ["", "w", "4", "4x", "every week", "-1w", "1.5w", "1W"])
def test_parse_duration_rejects_non_durations(value: str) -> None:
    with pytest.raises(ValueError, match="invalid duration"):
        parse_duration(value)
