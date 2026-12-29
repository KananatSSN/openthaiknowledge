"""ข้อ 9 — z = cis 30°, z³ = i, z⁶ = −1: |z − i|² = 1 and |1 + i|² = 2.

``c`` is the constant of the denominator. ``check`` works with the real and imaginary parts."""
from cmath import exp, pi

PARAMS = {'c': 2}
ANSWER = 0.5
VARIANTS = [{'c': 1}, {'c': 4}]


def solve(c=2):
    return 1 / ((c - 1) ** 2 + 1)


def check(c=2):
    z = exp(1j * pi / 6)
    w = (z - 1j) / (z ** 6 + z ** 3 + c)
    return w.real ** 2 + w.imag ** 2
