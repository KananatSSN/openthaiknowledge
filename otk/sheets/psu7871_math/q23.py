"""ข้อ 23 — eighth roots of −2567 in quadrant II sit at 5π/8 and 7π/8; ninth roots of 2024 there at 2π/3 and 8π/9. The four sums
are 31π/24 (quadrant III) and 109π/72, 37π/24, 127π/72 (quadrant IV): quadrant III or IV.

The answer is the possible quadrants. ``z`` = (n, sign, quadrant) and likewise ``w``. ``solve`` adds angles as fractions of π;
``check`` uses complex roots."""

from fractions import Fraction

PARAMS = {'z': (8, -1, 2), 'w': (9, 1, 2)}
ANSWER = (3, 4)
VARIANTS = [{'z': (4, -1, 2)}, {'w': (5, 1, 2)}, {'z': (8, -1, 1)}]


def solve(z=(8, -1, 2), w=(9, 1, 2)):
    def angles(n, sign, quad):
        base = Fraction(1) if sign < 0 else Fraction(0)
        out = []
        for k in range(n):
            a = (base + 2 * k) / n                      # in units of π
            if Fraction(quad - 1, 2) < a < Fraction(quad, 2):
                out.append(a)
        return out

    qs = set()
    for a in angles(*z):
        for b in angles(*w):
            s = (a + b) % 2
            assert s.denominator > 2 or s.numerator % 1
            qs.add(int(s * 2) + 1)
    return tuple(sorted(qs))


def check(z=(8, -1, 2), w=(9, 1, 2)):
    import cmath
    import math

    def roots(n, sign, quad):
        r = abs(sign * 1.0) ** (1 / n)
        out = []
        for k in range(n):
            c = cmath.rect(r, (math.pi * (sign < 0) + 2 * math.pi * k) / n)
            q = (1 if c.real > 0 else 2) if c.imag > 0 else (3 if c.real < 0 else 4)
            if q == quad:
                out.append(c)
        return out

    qs = set()
    for a in roots(*z):
        for b in roots(*w):
            c = a * b
            qs.add((1 if c.real > 0 else 2) if c.imag > 0 else (3 if c.real < 0 else 4))
    return tuple(sorted(qs))
