"""ข้อ 29 — f = x³ − 3x, g = x³ + 3x² − 3 and g′ = 3x(x + 2) < 0 on (−2, 0).

``check`` compares values of g in small steps on each interval."""
from fractions import Fraction as F

PARAMS = {'low': -2}
ANSWER = '4'
VARIANTS = [{'low': 2}]
_I = ((0, 2), (-3, -1), (-1, 1), (-2, 0))


def solve(low=-2):
    # a = −low/2 and g = x³ + 3a(x² − 1) falls between 0 and −2a
    lo, hi = sorted((0, low))
    return ', '.join(str(i) for i, (p, q) in enumerate(_I, 1) if lo <= p and q <= hi) or 'ไม่มี'


def check(low=-2):
    a, b = next((F(a, 2), F(b, 2)) for a in range(-20, 21) for b in range(-40, 41)
                if a and F(a + b, 2) == low and 3 * a + b == 0)

    def g(x):
        return x ** 3 + 3 * a * x * x + b
    out = []
    for i, (p, q) in enumerate(_I, 1):
        v = [g(p + F(k * (q - p), 40)) for k in range(41)]
        if all(s > t for s, t in zip(v, v[1:])):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
