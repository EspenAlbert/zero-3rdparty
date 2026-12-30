import pytest

from zero_3rdparty.hash_utils import short_hash


@pytest.mark.parametrize(
    ("text", "length", "expected"),
    [
        ("hello", 12, "2cf24dba5fb0"),
        ("hello", 8, "2cf24dba"),
        ("", 12, "e3b0c44298fc"),
    ],
)
def test_short_hash(text: str, length: int, expected: str) -> None:
    assert short_hash(text, length) == expected


def test_short_hash_is_deterministic_and_prefix_consistent() -> None:
    assert short_hash("same text") == short_hash("same text")
    assert short_hash("same text", length=6) == short_hash("same text")[:6]
