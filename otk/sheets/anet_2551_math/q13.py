"""ข้อ 13 — with u = 3^(1/(2x)): u² − 12u + 27 = 0, u = 3 or 9, so x = ½ or ¼ and the sum is ¾.

``p`` and ``k`` are the 27 and 4. ``check`` scans the printed equation."""
import math
from fractions import Fraction

PARAMS = {'p': 27, 'k': 4}
ANSWER = Fraction(3, 4)
VARIANTS = [{'p': 243, 'k': 28}, {'p': 81, 'k': 10}, {'p': 729, 'k': 30}]


def solve(p, k):
    d = math.sqrt(9 * k * k - 4 * p)
    return sum(1 / (2 * math.log((3 * k + s * d) / 2, 3)) for s in (1, -1))


def check(p, k):
    g = lambda x: math.log(3 ** (1 / x) + p, 3) - math.log(k, 3) - 1 - 1 / (2 * x)
    xs = [0.0503 + n / 1000 for n in range(5000)]
    total, count = 0, 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total, count = total + a, count + 1
    return total if count == 2 else None
