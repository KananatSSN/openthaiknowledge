"""ข้อ 31 — z̄ = z² also holds for the two complex cube roots of 1, so there are four.

``check`` tests numbers on circles, and the products of B."""
from math import cos, pi, sin, sqrt

PARAMS = {'count': 2}
ANSWER = '2'
VARIANTS = [{'count': 4}]


def solve(count=2):
    return '2' if count != 4 else 'ไม่มี'


def check(count=2):
    w = 1 / (2 + 1j) / (1 - 2j)
    one = abs(w * (1 - 2j) * (2 + 1j) - 1) < 1e-9 and 0 <= w.real <= 1 and 0 <= w.imag <= 1
    Z = {complex(round(r * cos(k * pi / 12), 12), round(r * sin(k * pi / 12), 12)) for r in (0, 0.5, 1, 2) for k in range(24)}
    two = len({(round(z.real, 6) + 0.0, round(z.imag, 6) + 0.0) for z in Z if abs(z.conjugate() - z * z) < 1e-9}) == count
    r = (-1, complex(0.5, sqrt(3) / 2), complex(0.5, -sqrt(3) / 2))
    three = all(abs(z ** 3 + 1) < 1e-9 for z in r)
    B = (-1, 1, -1j, 1j)
    four = all(a * b in B for a in B for b in B) and all(any(a * b == 1 for b in B) for a in B)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
