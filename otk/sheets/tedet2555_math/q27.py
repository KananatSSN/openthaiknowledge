"""ข้อ 27 — 61% must be whole, so there are 500 tourists.

``check`` tries the numbers of tourists; g is the 22 percent."""
from fractions import Fraction

PARAMS = {'g': 22}
ANSWER = 110
VARIANTS = [{'g': 26}]


def solve(g=22):
    n = next(n for n in range(451, 550) if n * (100 + g) % 200 == 0)
    return Fraction(n * g, 100)


def check(g=22):
    out = {2 * c - n for n in range(451, 550) for c in range(n // 2, n + 1) if 100 * c - 100 * (n - c) == g * n}
    return out.pop() if len(out) == 1 else None

