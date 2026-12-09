"""ข้อ 12 — set 1 (2, 7, 9, 9, 12) has range 10 and mode 9; set 2 (a + 1, a − 2, b, b − 1, 20, a < b < 20) has range 12 and mean 12, so
a − 2 = 8 (a = 10) and 2a + 2b + 18 = 60 (b = 11); the median of 11, 8, 11, 10, 12, 13, 17, 22 is 11.5.

The answer is that median. ``solve`` uses the two equations; ``check`` tries all a < b < 20 (halves included).
"""

import statistics
from fractions import Fraction

PARAMS = {"d_range": 2, "d_mean": 3}
ANSWER = 11.5
VARIANTS = [{"d_range": 4}, {"d_mean": 2}, {"d_range": 3, "d_mean": 1}]
SET1 = (2, 7, 9, 9, 12)


def _set2(a, b):
    return [a + 1, a - 2, b, b - 1, 20]


def _ok(a, b, d_range, d_mean):
    s1 = SET1
    s2 = _set2(a, b)
    mode1 = statistics.mode(s1)
    return a < b < 20 and max(s2) - min(s2) == max(s1) - min(s1) + d_range and Fraction(sum(s2), 5) == mode1 + d_mean


def _answer(a, b):
    return float(statistics.median([a + 1, a - 2, b, b - 1, 12, 13, 17, 22]))


def solve(d_range=2, d_mean=3):
    rng = max(SET1) - min(SET1) + d_range
    a = 20 - rng + 2                              # the least is a − 2
    b = Fraction((statistics.mode(SET1) + d_mean) * 5 - 18, 2) - a
    return _answer(a, b) if _ok(a, b, d_range, d_mean) else None


def check(d_range=2, d_mean=3):
    vals = [Fraction(k, 2) for k in range(-40, 40)]
    hits = {_answer(a, b) for a in vals for b in vals if _ok(a, b, d_range, d_mean)}
    return hits.pop() if len(hits) == 1 else None
