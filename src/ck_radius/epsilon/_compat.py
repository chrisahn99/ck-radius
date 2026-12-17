"""Python 3.9 compatibility for the epsilon package."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Any


def zip_strict(*iterables: Iterable[Any]) -> Iterator[tuple[Any, ...]]:
    """``zip_strict(*iterables)`` on every supported Python (``strict=`` is 3.10+).

    Raises ``ValueError`` if the iterables do not have the same length, as
    ``zip(strict=True)`` does.
    """
    sentinel = object()
    iterators = [iter(it) for it in iterables]
    while True:
        items = [next(it, sentinel) for it in iterators]
        done = [item is sentinel for item in items]
        if all(done):
            return
        if any(done):
            raise ValueError("zip_strict() arguments have different lengths")
        yield tuple(items)
