"""ข้อ 29 — −6x² + 12x − 6 = −6(x − 1)² = 0 gives 1 (option 1).

The answer is the sorted distinct roots of ax² + bx + c = 0. ``check`` searches fractions p/q."""

from fractions import Fraction

PARAMS = {'a': -6, 'b': 12, 'c': -6}
ANSWER = (1,)
VARIANTS = [{'b': -12}, {'a': -3, 'b': 12, 'c': -12}, {'b': 24, 'c': -24}]


def solve(a=-6, b=12, c=-6):
    import math
    d = b * b - 4 * a * c
    r = math.isqrt(d)
    assert d >= 0 and r * r == d
    rs = sorted({Fraction(-b - r, 2 * a), Fraction(-b + r, 2 * a)})
    return tuple(int(x) if x.denominator == 1 else float(x) for x in rs)


def check(a=-6, b=12, c=-6):
    out = set()
    for q in range(1, abs(a) + 1):
        for p in range(-2000, 2001):
            x = Fraction(p, q)
            if a * x * x + b * x + c == 0:
                out.add(x)
    return tuple(int(x) if x.denominator == 1 else float(x) for x in sorted(out))
