"""ข้อ 26 — 27 · 37 = 999.

``check`` tries all pairs; k is the factor 1 of a + b."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 935
VARIANTS = [{'k': 2}]


def solve(k=1):
    for d in range(1, 10):
        for m in (1, 2):
            a, b = 37 * m, Fraction(3 * d, m)
            if b.denominator == 1 and 10 <= b and (a - b) % 10 == 0:
                return 111 * d - k * (a + b)
    return None


def check(k=1):
    out = {a * b - k * (a + b) for a in range(10, 100) for b in range(a, 100) if a % 10 == b % 10 and 100 <= a * b < 1000 and len(set(str(a * b))) == 1}
    return out.pop() if len(out) == 1 else None

