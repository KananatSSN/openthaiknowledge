"""ข้อ 9 — 100/3, 378, 36√3, 10√2 and 11. The answer is the option number.

``check`` looks for a fraction equal to each value; o is the order of the printed options."""
from fractions import Fraction
from math import hypot, isqrt, sqrt

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 1
VARIANTS = [{'o': (3, 1, 2, 0, 4)}]


def solve(o=(0, 1, 2, 3, 4)):
    # squares of the five values
    sq = (Fraction(100, 3) ** 2, 378 ** 2, 36 ** 2 * 3, 200, 11 ** 2)
    root = lambda v: Fraction(isqrt(Fraction(v).numerator), isqrt(Fraction(v).denominator))
    return next(k for k, i in enumerate(o, 1) if root(sq[i]) ** 2 == sq[i] and root(sq[i]).denominator > 1)


def check(o=(0, 1, 2, 3, 4)):
    values = (100 / 3, 540 * 0.7, 12 * sqrt(144 - 36) / 2, hypot(10, 10), 308 / 28)
    ok = []
    for k, i in enumerate(o, 1):
        d = next((d for d in range(1, 500) if abs(values[i] * d - round(values[i] * d)) < 1e-7), None)
        if d is not None and d > 1:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

