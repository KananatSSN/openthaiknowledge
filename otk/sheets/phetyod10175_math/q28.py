"""ข้อ 28 — With u = log₆x: (1/3)log₆u = log₆u − log₆3, so u = 3^(3/2) and u² = 27.

``check`` bisects for u."""
from math import log

PARAMS = {'p': 3}
ANSWER = 27
VARIANTS = [{'p': 2}]


def solve(p=3):
    return p ** (2 * p / (p - 1))


def check(p=3):
    lo, hi = 1e-3, 1e6
    for _ in range(200):
        u = (lo + hi) / 2
        lo, hi = (u, hi) if log(u) / log(6 ** p) > log(u / p) / log(6) else (lo, u)
    return lo * lo
