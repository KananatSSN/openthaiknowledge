"""ข้อ 5 — 2a + b = 23 and 4a − b = 19 (a for ฌอน, b for เฌอ): a = 7, b = 9; the elder is 9.

The answer is the elder's age. ``check`` tries every pair of ages up to 100.
"""

from fractions import Fraction

PARAMS = {"s": 23, "d": 19}
ANSWER = 9
VARIANTS = [{"s": 20, "d": 22}, {"s": 17, "d": 7}, {"s": 25, "d": 29}]


def solve(s=23, d=19):
    a = Fraction(s + d, 6)
    b = s - 2 * a
    return int(max(a, b))


def check(s=23, d=19):
    hits = [max(a, b) for a in range(101) for b in range(101) if 2 * a + b == s and 4 * a - b == d]
    return hits[0] if len(hits) == 1 else None
