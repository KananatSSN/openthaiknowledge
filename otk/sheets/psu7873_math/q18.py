"""ข้อ 18 — the mean gives a + b = 16; the median must stay 7, so a = 7, b = 9 (63) beats a = 6, b = 10 (60), and 8 + 8 moves the
median to 8.

The answer is the largest ab. ``check`` tries every pair."""

from fractions import Fraction

PARAMS = {'rest': (3, 5, 7, 8, 10), 'm': 7}
ANSWER = 63
VARIANTS = [{'m': 8}, {'rest': (3, 5, 7, 9, 10)}, {'rest': (1, 2, 7, 8, 10)}]


def solve(rest=(3, 5, 7, 8, 10), m=7):
    s = 7 * m - sum(rest)
    best = None
    for a in range(1, s):
        b = s - a
        if sorted(rest + (a, b))[3] == m:
            best = max(best or 0, a * b)
    return best


def check(rest=(3, 5, 7, 8, 10), m=7):
    best = None
    for a in range(1, 100):
        for b in range(1, 100):
            d = sorted(rest + (a, b))
            if Fraction(sum(d), 7) == m and d[3] == m:
                best = max(best or 0, a * b)
    return best
