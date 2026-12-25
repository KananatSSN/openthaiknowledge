"""ข้อ 35 — the quotient is real only for |zⱼ| = 1, so 1/zⱼ is the conjugate of zⱼ and the two sums have the same size: 1/1007.

``v`` is the size of the sum of 1/zⱼ. ``check`` builds 2014 such numbers."""
import cmath
import math
from fractions import Fraction

PARAMS = {'v': Fraction(1, 1007)}
ANSWER = Fraction(1, 1007)
VARIANTS = [{'v': 0}, {'v': 1}, {'v': Fraction(3, 2)}]


def solve(v):
    return v


def check(v):
    w = 2 + 3j
    real = lambda z: abs(((w - w.conjugate() * z) / (1 - z)).imag) < 1e-6
    assert not real(1.1j) and not real(0.5 + 0.2j)
    half = math.acos(float(v) / 2)                        # two numbers with a sum of size v
    Z = [cmath.exp(1j * (2 + half)), cmath.exp(1j * (2 - half))]
    for k in range(1, 1007):
        Z += [cmath.exp(3j * k / 1007), -cmath.exp(3j * k / 1007)]
    assert len(Z) == 2014 and all(z != 1 and real(z) for z in Z)
    assert abs(abs(sum(1 / z for z in Z)) - v) < 1e-9
    return abs(sum(Z))
