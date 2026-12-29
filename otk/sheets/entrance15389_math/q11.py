"""ข้อ 11 — z³ = cis 45°, so z⁴ = z · cis 45°: 4 cis 60° + 1 + 2 cis 300° = 4 + √3 i.

``check`` finds the roots by their quadrants and multiplies."""
from cmath import exp, pi
from math import sqrt

PARAMS = {'c': (4, -1, 2)}
ANSWER = '3'
VARIANTS = [{'c': (2, -2, 2)}]


def _pick(v):
    options = (4, complex(1 + 3 * sqrt(3), 1), complex(4, sqrt(3)), 1 + 3 * sqrt(3))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if abs(o - v) < 1e-9)


def solve(c=(4, -1, 2)):
    a, b, g = c
    return _pick(complex((a + g) / 2 - b, (a - g) * sqrt(3) / 2))


def check(c=(4, -1, 2)):
    w = (1 + 1j) / sqrt(2)
    z = [w ** (1 / 3) * exp(2j * pi * k / 3) for k in range(3)]
    assert all(abs(sqrt(2) * t ** 3 - 1 - 1j) < 1e-9 for t in z)
    al = next(t for t in z if t.real > 0 and t.imag > 0)
    be = next(t for t in z if t.real < 0 and t.imag > 0)
    ga = next(t for t in z if t not in (al, be))
    return _pick(sum(k * t * t * t * t for k, t in zip(c, (al, be, ga))))
