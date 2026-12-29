"""ข้อ 23 — z³ = cis 45°, so the roots are cis 15°, 135°, 255°; both z₁z₃ and z₂² are cis 270° = −i.

``check`` finds the roots by Newton steps and sorts them by quadrant."""
from cmath import exp
from math import pi, sqrt

PARAMS = {'power': 2}
ANSWER = '0 - 2i'
VARIANTS = [{'power': 3}, {'power': 4}]


def _show(z):
    return f'{round(z.real, 6) + 0.0:g} {"-" if z.imag < 0 else "+"} {abs(round(z.imag, 6)):g}i'


def solve(power=2):
    return _show(exp(1.5j * pi) + exp(0.75j * pi * power))


def check(power=2):
    roots = {}
    for z in (1 + 0.3j, -1 + 1j, -0.3 - 1j):
        for _ in range(100):
            z -= ((1 - 1j) * z ** 3 - sqrt(2)) / (3 * (1 - 1j) * z * z)
        roots[(z.real > 0, z.imag > 0)] = z
    return _show(roots[True, True] * roots[False, False] + roots[False, True] ** power)
