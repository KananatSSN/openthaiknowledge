"""ข้อ 25 — the three lie 120° apart, so Re(z₁z̄₂) = −1/2 and |z₁ − z₂| = √3.

``check`` finds the angle that makes the sum zero."""
from cmath import exp
from math import pi, sqrt

PARAMS = {'re': 0.5, 'gap': sqrt(3)}
ANSWER = 'ข'
VARIANTS = [{'re': -0.5}, {'gap': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(re=0.5, gap=sqrt(3)):
    return _label(abs(re + 0.5) < 1e-12, abs(gap * gap - 3) < 1e-9)


def check(re=0.5, gap=sqrt(3)):
    z1 = exp(0.3j)
    pairs = [(z1, z1 * exp(1j * pi * k / 180)) for k in range(360)
             if abs(abs(z1 + z1 * exp(1j * pi * k / 180)) - 1) < 1e-9]
    assert len(pairs) == 2
    return _label(all(abs((p * q.conjugate()).real - re) < 1e-9 for p, q in pairs),
                  all(abs(abs(p - q) - gap) < 1e-9 for p, q in pairs))
