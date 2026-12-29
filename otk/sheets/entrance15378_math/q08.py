"""ข้อ 8 — a = 12, c = 24, b = 6; 24 of the 32 are reached at the top of 6–8.

``check`` counts up the cumulative column."""
from fractions import Fraction as F

PARAMS = {'cum': (6, 18, None, 28, 32), 'f4': 4, 'part': F(3, 4)}
ANSWER = 8.5
VARIANTS = [{'part': F(1, 2)}, {'part': F(1, 4)}]


def solve(cum=(6, 18, None, 28, 32), f4=4, part=F(3, 4)):
    full = [cum[0], cum[1], cum[3] - f4, *cum[3:]]
    need = cum[-1] * part
    i = next(i for i, c in enumerate(full) if c >= need)
    before = full[i - 1] if i else 0
    return F(-1, 2) + 3 * i + 3 * (need - before) / (full[i] - before)


def check(cum=(6, 18, None, 28, 32), f4=4, part=F(3, 4)):
    freq = [cum[0], cum[1] - cum[0], cum[3] - f4 - cum[1], f4, cum[4] - cum[3]]
    assert sum(freq) == cum[-1]
    lo, hi = -0.5, 14.5
    for _ in range(100):
        x = (lo + hi) / 2
        below = sum(f * min(max((x + 0.5 - 3 * i) / 3, 0), 1) for i, f in enumerate(freq))
        lo, hi = (x, hi) if below < cum[-1] * part else (lo, x)
    return round(lo, 9)
