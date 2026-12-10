"""ข้อ 27 — x² − 7x − 44 = (x + 4)(x − 11) gives −4 and 11 (option 2).

The answer is the sorted distinct roots of ax² + bx + c = 0. ``check`` searches fractions p/q."""

from fractions import Fraction

PARAMS = {'a': 1, 'b': -7, 'c': -44}
ANSWER = (-4, 11)
VARIANTS = [{'c': -30}, {'b': 7}, {'a': 2, 'b': -3, 'c': -20}]


def solve(a=1, b=-7, c=-44):
    import math
    d = b * b - 4 * a * c
    r = math.isqrt(d)
    assert d >= 0 and r * r == d
    rs = sorted({Fraction(-b - r, 2 * a), Fraction(-b + r, 2 * a)})
    return tuple(int(x) if x.denominator == 1 else float(x) for x in rs)


def check(a=1, b=-7, c=-44):
    out = set()
    for q in range(1, abs(a) + 1):
        for p in range(-2000, 2001):
            x = Fraction(p, q)
            if a * x * x + b * x + c == 0:
                out.add(x)
    return tuple(int(x) if x.denominator == 1 else float(x) for x in sorted(out))
