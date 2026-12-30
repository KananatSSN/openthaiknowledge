"""ข้อ 17 — The quarter disc below y = 2 has the area 2√3 + 4π/3 and the part above it 8π/3 − 2√3, so
A + B = (2√3 + 4π/3 − π) + (8 − 8π/3 + 2√3) = 8 + 4√3 − 7π/3 and the sum is 52/3.

``check`` adds thin strips and finds the numbers again; a is half of the side."""
from fractions import Fraction
from math import pi, sqrt

PARAMS = {'a': 2}
ANSWER = 52 / 3
VARIANTS = [{'a': 4}]


def solve(a=2):
    # everything grows with a²/4
    k = Fraction(a * a, 4)
    return float(4 * k + 3 + Fraction(7, 3) * k + 8 * k)


def check(a=2):
    n, total = 40000, 0.0
    for j in range(n):
        y = (j + 0.5) * a / n
        total += sqrt(4 * a * a - y * y) - sqrt(a * a - y * y)                # strip of A
        total += 2 * a - sqrt(max(0.0, 4 * a * a - (y + a) ** 2))             # strip of B
    area = total * a / n
    found = [p + 3 + r3 / 3 + s for p in range(1, 40) for s in range(1, 80) for r3 in (round(3 * (s + p * sqrt(3) - area) / pi),)
             if 0 < r3 < 60 and abs(s + p * sqrt(3) - r3 * pi / 3 - area) < 2e-5 and s == 2 * p]
    assert len(found) == 1
    return found[0]
