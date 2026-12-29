"""ข้อ 8 — 18.5 is the top of the first class, so a = n/4 with n = a + 15; half of 20 is reached at the top of 22–24.

``check`` tries every a and reads both places off the table."""
from fractions import Fraction as F

PARAMS = {'rest': (2, 3, 6, 4)}
ANSWER = 24.5
VARIANTS = [{'rest': (4, 6, 3, 2)}, {'rest': (1, 1, 6, 4)}]


def solve(rest=(2, 3, 6, 4)):
    a = F(sum(rest), 3)
    need, at = F(4 * a, 2) - a, F(37, 2)
    for f in rest:
        if need <= f:
            return at + 3 * need / f
        need, at = need - f, at + 3


def check(rest=(2, 3, 6, 4)):
    def place(freq, part):
        lo, hi = 15.5, 30.5
        for _ in range(100):
            x = (lo + hi) / 2
            below = sum(f * min(max((x - 15.5 - 3 * i) / 3, 0), 1) for i, f in enumerate(freq))
            lo, hi = (x, hi) if below < part * sum(freq) else (lo, x)
        return lo
    a = next(a for a in range(1, 100) if abs(place((a, *rest), 0.25) - 18.5) < 1e-9)
    return place((a, *rest), 0.5)
