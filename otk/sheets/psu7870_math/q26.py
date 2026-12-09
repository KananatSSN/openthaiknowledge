"""ข้อ 26 — two sides w and one side 200 − 2w: w(200 − 2w) is largest at w = 50, 5000 m².

The answer is the largest area. ``check`` tries widths in quarter metres."""

from fractions import Fraction

PARAMS = {'fence': 200}
ANSWER = 5000
VARIANTS = [{'fence': 100}, {'fence': 120}, {'fence': 400}]


def solve(fence=200):
    v = Fraction(fence * fence, 8)
    return int(v) if v.denominator == 1 else float(v)


def check(fence=200):
    best = max(Fraction(k, 4) * (fence - 2 * Fraction(k, 4)) for k in range(0, 2 * fence + 1))
    return int(best) if best.denominator == 1 else float(best)
