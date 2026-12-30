"""ข้อ 22 — E has e = √3/2 and foci (±√3, 0), so H has e = 2/√3, a² = 3, c = 2, b² = 1: (2, 0) is a focus and the equations are wrong.

``check`` finds a and c from the conditions and tests the options; k is the 4 in x² + ky² = 4."""
from math import sqrt

PARAMS = {'k': 4}
ANSWER = 'ข'
VARIANTS = [{'k': 2.5}]


def solve(k=4):
    # c_E² = 4 − 4/k = a², e_H = 2/c_E, so c_H = 2 for every k
    a2 = 4 - 4 / k
    b2 = 4 - a2
    good = (a2 == 3 and b2 == 2, True, abs(4 / a2 - 5 / 3) < 1e-12, a2 == 1)
    return ', '.join(n for n, ok in zip('กขคง', good) if ok)


def check(k=4):
    ce = sqrt(4 - 4 / k)
    a, e = ce, 1 / (ce / 2)
    c = a * e
    b2 = c * c - a * a
    near = [abs(a * a - 3) + abs(b2 - 2) < 1e-9, abs(c - 2) < 1e-9, abs(e - sqrt(5 / 3)) < 1e-9, abs(a * a - 1) + abs(b2 - 1 / 3) < 1e-9]
    return ', '.join(n for n, ok in zip('กขคง', near) if ok)
