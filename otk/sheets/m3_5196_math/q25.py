"""ข้อ 25 — (x − 3)(x + 7) = x² + 4x − 21 = 0 gives 3 and −7 (option 3).

The answer is the sorted distinct roots of ax² + bx + c = 0. ``check`` searches fractions p/q."""

from fractions import Fraction

PARAMS = {'a': 1, 'b': 4, 'c': -21}
ANSWER = (-7, 3)
VARIANTS = [{'c': -12}, {'b': -4}, {'a': 2, 'b': 5, 'c': -3}]


def solve(a=1, b=4, c=-21):
    import math
    d = b * b - 4 * a * c
    r = math.isqrt(d)
    assert d >= 0 and r * r == d
    rs = sorted({Fraction(-b - r, 2 * a), Fraction(-b + r, 2 * a)})
    return tuple(int(x) if x.denominator == 1 else float(x) for x in rs)


def check(a=1, b=4, c=-21):
    out = set()
    for q in range(1, abs(a) + 1):
        for p in range(-2000, 2001):
            x = Fraction(p, q)
            if a * x * x + b * x + c == 0:
                out.add(x)
    return tuple(int(x) if x.denominator == 1 else float(x) for x in sorted(out))
