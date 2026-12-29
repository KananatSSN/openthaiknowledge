"""ข้อ 7 — The right side is (sin 3x + sin 5x)², so sin 3x sin 5x = 0: multiples of π/3 and π/5 in [0, π).

``check`` tests the printed equation at every multiple of π/120; m and n are the two multiples of x."""
from fractions import Fraction
from math import cos, pi, sin

PARAMS = {'m': 3, 'n': 5}
ANSWER = '{0, π/5, π/3, 2π/5, 3π/5, 2π/3, 4π/5}'
VARIANTS = [{'m': 2, 'n': 4}]


def show(values):
    out = []
    for v in sorted(values):
        top = 'π' if v.numerator == 1 else f'{v.numerator}π'
        out.append('0' if v == 0 else f'{top}/{v.denominator}')
    return '{' + ', '.join(out) + '}'


def solve(m=3, n=5):
    return show({Fraction(k, d) for d in (m, n) for k in range(d)})


def check(m=3, n=5):
    found, before = set(), None
    for k in range(120):
        x = k * pi / 120
        gap = sin(m * x) ** 2 + sin(n * x) ** 2 - 4 * sin((m + n) / 2 * x) ** 2 * cos((n - m) / 2 * x) ** 2
        if abs(gap) < 1e-12:
            found.add(Fraction(k, 120))
        elif before is not None and gap * before[1] < 0:
            # a sign change must come from a grid point between
            assert k - before[0] == 2
        if abs(gap) >= 1e-12:
            before = (k, gap)
    return show(found)
