"""ข้อ 7 — the circle (diameter 7) meets each small half circle (diameter 7) in a lens of r²(π/2 − 1) = 7; the shaded area is the circle
and the two half circles (77) less both copies of each lens: 77 − 28 = 49 cm².

The answer is the shaded area with π = 22/7. The shading is read as the transcript describes it. ``check`` counts grid points with
numpy and rescales π to 22/7."""

from fractions import Fraction

PARAMS = {'D': 14}
ANSWER = 49
VARIANTS = [{'D': 28}, {'D': 42}, {'D': 56}]
NOTE = 'The white petals are the overlaps of the circle with the small half circles.'


def solve(D=14):
    r = Fraction(D, 4)
    pi = Fraction(22, 7)
    lens = r * r * (pi / 2 - 1)
    v = pi * r * r + pi * r * r - 2 * 2 * lens
    return int(v) if v.denominator == 1 else float(v)


def check(D=14):
    import math
    import numpy as np
    r = D / 4
    n = 2001
    xs = np.linspace(-2 * r, 2 * r, n)
    ys = np.linspace(0, 2 * r, n // 2)
    X, Y = np.meshgrid(xs, ys)
    circ = X ** 2 + (Y - r) ** 2 <= r * r
    s1 = ((X + r) ** 2 + Y ** 2 <= r * r)
    s2 = ((X - r) ** 2 + Y ** 2 <= r * r)
    shaded = circ ^ (s1 | s2)
    area = shaded.mean() * (4 * r) * (2 * r) * (22 / 7) / math.pi
    return int(round(area))
