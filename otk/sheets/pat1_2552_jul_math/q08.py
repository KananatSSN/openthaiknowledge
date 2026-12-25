"""ข้อ 8 — (a − 5)² = a² − 5 gives a = 3, and (3 − 5)·9 = −18.

5 is ``k``. ``check`` tries a in quarters."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = -18
VARIANTS = [{'k': 3}, {'k': 1}, {'k': 7}]


def solve(k):
    a = Fraction(k + 1, 2)
    return (a - k) * a * a


def check(k):
    f, g = (lambda x: x - k), (lambda x: x * x)
    out = [f(a) * g(a) for a in (Fraction(n, 4) for n in range(-80, 81)) if g(f(a)) == f(g(a))]
    return out[0] if len(out) == 1 else None
