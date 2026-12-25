"""ข้อ 44 — the misprints are on pages 1, 3, 7, 13, …, that is n² − n + 1. n = 22 gives page 463 and n = 23 page 507: 22 misprints.

``pages`` is the 500. ``check`` turns the pages one gap at a time."""
from math import isqrt

PARAMS = {'pages': 500}
ANSWER = 22
VARIANTS = [{'pages': 507}, {'pages': 100}, {'pages': 6}]


def solve(pages):
    return (1 + isqrt(4 * pages - 3)) // 2


def check(pages):
    page, clean, count = 1, 1, 0
    while page <= pages:
        count += 1
        page += clean + 1
        clean += 2
    return count
