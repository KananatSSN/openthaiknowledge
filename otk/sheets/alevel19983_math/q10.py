"""ข้อ 10 — The numerator is (x − 1)(f(x) + 2), so f(x) = g(x)(x + 4) − 2; f(1) = 8 and f(−4) = −2 add to 6.

The page prints "x = −4, 1" where x ≠ −4, 1 is meant (another copy of the paper prints ≠).
``check`` takes g constant and reads f next to 1 and −4."""
from fractions import Fraction

PARAMS = {'g1': 2, 'c': 2, 'm': 4}
ANSWER = 6
VARIANTS = [{'g1': 3}, {'c': 5}, {'m': 6}]


def solve(g1=2, c=2, m=4):
    return g1 * (1 + m) - 2 * c


def check(g1=2, c=2, m=4):
    def f(x):                                    # g(x)(x − 1)(x + m) = x·f + cx − f − c
        return (g1 * (x - 1) * (x + m) - c * x + c) / (x - 1)
    e = Fraction(1, 1000)
    return sum((f(a + e) + f(a - e)) / 2 for a in (1, -m))
