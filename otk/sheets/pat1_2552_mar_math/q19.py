"""ข้อ 19 — with t = log₃ x: t = 1 + 2/t, t = 2 or −1, so x = 9 or ⅓ and the sum is 28/3 ≈ 9.33, in [8, 12).

9 is ``k``. ``check`` scans the printed equation."""
import math
from fractions import Fraction

PARAMS = {'k': 9}
ANSWER = Fraction(28, 3)
TOL = 1e-6
VARIANTS = [{'k': 729}, {'k': 3 ** 12}, {'k': 1}]


def solve(k):
    d = math.sqrt(1 + 4 * math.log(k, 3))
    return sum(3 ** t for t in ((1 + d) / 2, (1 - d) / 2) if abs(t) > 1e-9)


def check(k):
    g = lambda t: t - 1 - math.log(k) / (t * math.log(3))
    ts = [-8.0037 + n / 100 for n in range(1700)]
    total = 0
    for a, b in zip(ts, ts[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            if abs(g(a)) < 1e-6:                          # not the jump at x = 1
                total += 3 ** a
    return total
