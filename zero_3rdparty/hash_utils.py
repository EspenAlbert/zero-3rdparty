"""Deterministic short content hashes, e.g. stable ids derived from text."""

from __future__ import annotations

import hashlib


def short_hash(text: str, length: int = 12) -> str:
    """
    A stable, short id: the sha256 hexdigest prefix of `text`.

    >>> short_hash("hello")
    '2cf24dba5fb0'
    >>> short_hash("hello", length=8)
    '2cf24dba'
    >>> short_hash("hello") == short_hash("hello")
    True
    >>> short_hash("") != short_hash("x")
    True
    """
    return hashlib.sha256(text.encode()).hexdigest()[:length]
