"""ข้อ 9 — y = 2x² on [−2, 3]: the least is 0 (at x = 0), the greatest 18 (at x = 3).

The answer is (least, greatest). ``check`` scans the interval."""

from fractions import Fraction

PARAMS = {'a': 2, 'lo': -2, 'hi': 3}
ANSWER = (0, 18)
VARIANTS = [{'lo': 1}, {'hi': 1}, {'a': 3, 'lo': -4, 'hi': 2}]


def solve(a=2, lo=-2, hi=3):
    lo_v = 0 if lo <= 0 <= hi else a * min(lo * lo, hi * hi)
    return (lo_v, a * max(lo * lo, hi * hi))


def check(a=2, lo=-2, hi=3):
    vals = [a * (lo + (hi - lo) * Fraction(k, 600)) ** 2 for k in range(601)]
    m, M = min(vals), max(vals)
    return (int(m) if m.denominator == 1 else float(m), int(M) if M.denominator == 1 else float(M))
