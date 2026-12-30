"""ข้อ 28 — B = 5A + 35 and B = 8A + 5.

``check`` tries all two-digit numbers; t is the 5 taken from B."""
from fractions import Fraction

PARAMS = {'t': 5}
ANSWER = 95
VARIANTS = [{'t': 2}]


def solve(t=5):
    A = Fraction(5 * 7 - t, 8 - 5)
    return A + 8 * A + t


def check(t=5):
    out = [a + b for a in range(10, 100) for b in range(10, 100) if 5 * (a + 7) == b and 8 * a == b - t]
    return out[0] if len(out) == 1 else None

