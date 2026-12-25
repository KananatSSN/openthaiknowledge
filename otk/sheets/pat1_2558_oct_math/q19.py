"""ข้อ 19 — (9 − 7i)/(3 + i) = 2 − 3i. With z = a + bi the equation is (a + 7b) + (a + 3b)i = 6 − 2i, so z = −8 + 2i.
|z + 8| = 2 (ก), |z + 3i| = √89, |iz + 2| = 8 (ค): ก and ค.

``right`` is the right side and ``claims`` the three moduli. ``check`` solves for a and b from trial values."""
import math
from fractions import Fraction

PARAMS = {'right': (6, -2), 'claims': (2, 10, 8)}
ANSWER = 'กค'
VARIANTS = [{'claims': (2, math.sqrt(89), 7)}, {'right': (-8, -8), 'claims': (0, math.sqrt(73), 8)},
            {'right': (7, 3), 'claims': (1, 4, 1)}]


def solve(right, claims):
    b = Fraction(right[0] - right[1], 4)
    a = right[0] - 7 * b
    facts = ((a + 8) ** 2 + b * b, a * a + (b + 3) ** 2, (2 - b) ** 2 + a * a)
    return ''.join(n for n, f, c in zip('กขค', facts, claims) if math.isclose(f, c * c, abs_tol=1e-9)) or 'ไม่มี'


def check(right, claims):
    left = lambda z: (1 + 1j) * z.conjugate() - (9 - 7j) * (z.conjugate() - z) / (3 + 1j)
    u, v, w = left(1 + 0j), left(1j), complex(*right)
    den = u.real * v.imag - u.imag * v.real
    z = complex((w.real * v.imag - w.imag * v.real) / den, (u.real * w.imag - u.imag * w.real) / den)
    assert abs(left(z) - w) < 1e-9
    facts = (abs(z + 8), abs(z + 3j), abs(1j * z + 2))
    return ''.join(n for n, f, c in zip('กขค', facts, claims) if abs(f - c) < 1e-6) or 'ไม่มี'
